---
name: Improve Your Personal Digital Security
goal: Set up a secure, stable and efficient personal digital environment.
objectives: 

  - Understand how modern operating systems work and make an informed choice
  - Gain technical autonomy in Linux
  - Implement the best security practices on a personal computer
  - Enhance the security of web browsing and mobile usage through open-source tools and appropriate settings
  - Implement the necessary protections on a home network

---

# A step closer to digital sovereignty


In a world where digital devices are everywhere but rarely mastered, learning how to secure your own IT environment is a necessity. Whether it's your computer, browser, phone, or home network, each of these elements can be a potential gateway to your privacy. This course helps you regain control of your digital devices.


It's not just about knowing best practices: it's about understanding what you're using, how you're using it, and what that means for your security. This SCU202 course provides an in-depth introduction to the technical fundamentals of operating systems, introduces you to the practical use of Linux, and guides you in setting up a stable, functional, and resilient work environment.


Throughout the modules of the course,you will discover how to verify the integrity of the software you install, encrypt your data effectively, use your browser and phone with minimum data leakage, and strengthen the security of your home network.


This course targets intermediate users who want to go further in mastering their digital tools. It is based on a practical approach, focused on autonomy and sovereignty, to build safer and more conscious daily IT habits, following the motto "*Don't Trust, Verify*".


+++

# Introduction

<partId>8b696bba-e6f6-47d9-ba30-fe4b75636b88</partId>


## Course overview

<chapterId>7bf90137-7387-462d-884f-fe48e812b739</chapterId>


### Welcome

Welcome to the SCU202 course, the follow-up to the SCU101 course, which will take you further in your mastery of IT security by emphasizing individual sovereignty, privacy protection, and secure management of your personal data.

### What you will learn

By the end of this course, you will be able to:

- **Choose your operating system with full knowledge**: compare Linux, Windows and macOS, and pick the Linux distribution and desktop environment that best fit your needs.
- **Install and use Ubuntu**: install and configure Ubuntu, and take your first steps from the graphical interface to the terminal.
- **Harden your computer**: protect access to your machine, apply the principle of least privilege, separate your uses with sessions, virtual machines and sandboxing, and keep your system and software up to date.
- **Verify and protect your data**: check the integrity and authenticity of the software you download, back up and encrypt your data, and clean the metadata of your files.
- **Browse the web more safely**: choose a browser based on its rendering engine, and apply concrete best practices against phishing, tracking and risky extensions.
- **Take back control of your phone**: understand the strengths and limits of Android, iOS and open-source alternatives, secure your smartphone for everyday use, and communicate through secure messaging.
- **Secure your home network**: choose and configure your router, strengthen your Wi-Fi, segment your network, manage DNS, and monitor it to detect anomalies.

### Curriculum

Here's an overview of what you'll discover throughout SCU202 course. The course is organized into six parts:


**Part 1, Introduction.** The course begins with a brief review of the concepts covered in SCU101 which will ensure that you're  fully up to date on the fundamental principles necessary to properly approach what follows.


**Part 2, From click to terminal: mastering Linux.** This part introduces the GNU/Linux system, a pillar of digital sovereignty. You'll explore the differences between Linux, Windows and macOS, discover the fascinating history of Linux and free software, and understand why Linux is often synonymous with security and freedom.


Next, you'll learn how to choose the Linux distribution that best fits your needs and desktop environment. Finally, you will take your first steps with Ubuntu through a detailed installation and configuration guide.


![Ubuntu terminal running sudo apt update && sudo apt full-upgrade, waiting for the sudo password before acting with administrator rights](assets/fr/064.webp)


**Part 3, Securing your computer.** In this section, you will learn how to strengthen the security of your computer. We will approach methods to effectively protect your access and separate your uses. You'll understand the importance of regular system and software updates to minimize potential vulnerabilities.


You'll also be trained to verify the integrity and authenticity of downloaded software to avoid infection or compromise, as well as using encryption effectively to secure your personal data and backups. Finally, you'll discover why and how to clean up your files' metadata to protect your privacy online.


![Ubuntu terminal running gpg --verify on the Sparrow 2.2.3 manifest, with the highlighted line reporting a good signature from Craig Raw](assets/fr/235.webp)


**Part 4, The browser: an OS within the OS.** Nowadays, web browsers are everywhere in our daily digital lives, and are often the primary target for cyberattacks. In this section, we retrace the history of browsers and their evolution.


You'll then discover an overview of today's rendering engines and browsers, their pros and cons, along with concrete best practices to secure your browsing as much as possible.


![Web browser market share chart, 1994 to 2005: Mosaic gives way to Netscape, then Internet Explorer passes 90% before Firefox appears](assets/fr/098.webp)


**Part 5, Taking back control of your phone.** Today, our smartphones are extensions of both our personal and professional lives, making it so important to control their security. We'll explore in detail the various mobile operating systems, their advantages and limitations, while discovering open source alternatives to regain full sovereignty over your device.


You'll then learn the best practices for everyday security, from updates to separating your personal and professional data. Finally, you'll discover secure communication tools and alternative open source applications to enhance the privacy and security of your phone.


![Smartphone lock methods ranked: password and PIN code in green, face and fingerprint biometrics in yellow, unlock pattern and no lock in red](assets/fr/142.webp)


**Part 6, Securing your local network.** Your home network is an important critical point when it comes to security. We'll start by taking a look at how a local network works, before moving on to the practical steps involved in securing it effectively.


You'll learn how to choose and configure a secure router, segment your network, strengthen your Wi-Fi network, and deploy monitoring tools to quickly detect any anomalies.


![Diagram of a request to planb.network going from the laptop through router, modem and ISP to the Plan ₿ Network server, and the page coming back](assets/fr/193.webp)


To wrap up the course, you'll be able to attempt the final exam to obtain your certificate and verify your comprehension of the topics discussed.


![Plan ₿ Network completion diplomas and certificates fanned out around a stamp icon: the certificate earned by passing the final exam](assets/fr/274.webp)


Are you ready to fully take control of your IT security, strengthen your individual sovereignty and guarantee your online privacy? Let's go!

### About the course author

**[Loïc Morel](https://planb.academy/professors/loic-morel)** writes educational content about Bitcoin. Loïc is behind [Pandul](https://www.pandul.fr/), and you can also follow Loïc's work on [Twitter](https://twitter.com/Loic_Pandul) and on Nostr.



## Essential recap of SCU101

<chapterId>26cfac35-a3bb-4657-95b3-8508bedfa903</chapterId>


Before starting the SCU202 course, I'd like to briefly review the fundamental concepts covered in the previous course("SCU101") in this chapter.


Moreover, if you're still a computer beginner and haven't taken SCU101, I strongly recommend starting with that first course before moving on to this one. The basics covered in SCU101 will not be repeated here. I will therefore not return to basic security practices, nor on the use of VPNs, password managers, or two-factor authentication. And yet, all these concepts are essential to master before moving on to more advanced uses, which we'll cover in the following chapters.


The SCU101 course was an introductory course designed to establish a solid base in digital hygiene for beginner and intermediate users in IT. Its aim was to improve daily security, privacy and digital sovereignty.


https://planb.academy/courses/99c46148-7080-4915-a7e0-9df0e145cd47

### Secure online browsing


Internet browsing is often the main entry point for cybersecurity threats. In SCU101, we saw that it is important to stay vigilant, especially when it comes to downloads. Download only files from reliable sources, and prefer open-source software, which often benefits from greater transparency and community control.


Another good practice covered in the course involved cookies, those little files stored on your computer when you visit websites. You should regularly delete or limit them to protect your privacy.


Generally speaking, secure browsing requires a certain amount of caution: avoid clicking on unknown links, avoid suspicious sites, and use a secure, up-to-date browser.


![Tor Browser logo next to a laptop showing its home page, “Explore. Privately.”: a secure browser for safer browsing](assets/fr/268.webp)


### Understanding VPNs and securing your Internet connection


SCU101 introduced you to the concept of a VPN (Virtual Private Network). In practical terms, a VPN encrypts your internet traffic by creating a secure tunnel between your device and a remote server. However, not all VPNs are the same:  prioritize transparent, reliable providers that allow anonymous signup, such as Mullvad, ProtonVPN or IVPN. These VPNs ensure you optimal privacy without collecting your personal data unnecessarily.


Moreover, we had seen that on public Wi-Fi networks, the connection is particularly exposed. That's why using a VPN is essential. If you can't use one, connect only to HTTPS sites to protect your data exchanges.


![Diagram comparing a connection without VPN, unencrypted through the ISP, and with VPN, encrypted from the VPN client to the VPN server](assets/fr/269.webp)


### Careful use of your computer


Security also means knowing your operating system (OS). You've explored the three main OSes: Windows, macOS and Linux, each with its own security features. On Windows especially, an up-to-date antivirus is essential to detect and block malware.


![Ubuntu logo next to a laptop showing the Ubuntu desktop: Linux, one of the three main operating systems with Windows and macOS](assets/fr/270.webp)


SCU101 also warned you to never plug in unknown USB drives into your computer, as they may contain malware that could infect your system.


### Protecting against cyber attacks and managing backups


An essential part of SCU101 training was understanding cyber attacks. Viruses don't just appear on their own: they usually require your unintentional intervention, such as downloading an infected file or opening a fraudulent link in an e-mail.


One of the most common attacks is phishing, in which fraudulent messages are sent to encourage you to disclose sensitive data. When facing these attacks, systematically check the sender, and avoid clicking on links or opening attachments from unknown or suspicious sources.


Another major threat is ransomware, which blocks your data by encrypting it and demanding a ransom. To deal with this, regular backup of your data is essential.


![Laptop showing the WannaCry ransomware window: the files are encrypted and a ransom in bitcoin is demanded before a countdown ends](assets/fr/271.webp)


### Secure your mailboxes effectively


SCU101 particularly emphasized the importance of securing your e-mail, the gateway to all your other online accounts. A compromised mailbox allows the hackers to reset the passwords of almost all your accounts via the usual e-mail recovery procedures.


So you've seen the importance of creating secure, dedicated e-mail addresses. It is wise to have a specific e-mail address reserved for account recovery, separate from your main address.


![Proton Mail logo next to a laptop showing its inbox: a secure e-mail service for a dedicated address](assets/fr/272.webp)


### The importance of password managers


Digital security heavily relies on the quality of your passwords. SCU101 explained why using a password manager is essential: these tools enable you to generate and store complex, unique and random passwords for each service you use.


Password managers greatly simplify the task for you, since you only have to remember one master password for all the others.


![Bitwarden and KeePass logos: two password managers that generate and store a unique password for each service](assets/fr/273.webp)


### Two-factor authentication (2FA)


Finally, SCU101 introduced you to two-factor authentication (2FA). The principle consists of performing authentication in two separate steps: your usual password and a second factor, like a hardware key such as a YubiKey, or a temporary code generated by an application like Aegis or Ente Auth.


2FA protects your accounts considerably better: even if your password is compromised, access remains impossible without the second factor. Be aware that codes sent by SMS or e-mail are less secure, as they can be intercepted or diverted.


___


This reminder of the fundamentals will serve as a base for our SCU202 course, where we'll go much deeper into mastering cybersecurity techniques, to better protect your individual sovereignty, your privacy and your personal data overall.


# From click to terminal: mastering Linux

<partId>e28895b3-2b09-4811-8031-5abc1f14fde2</partId>


## Linux, Windows, macOS: which is right for you?

<chapterId>598cdecb-f90c-4382-b13c-0ba5a9dfeede</chapterId>


Let's start this SCU202 course with the basics: your computer's operating system (OS). Not only does it determine your choice of hardware, but also your security, ease of use and ability to customize your machine.


Before going into the technical details of Linux in the next chapters, it's important to understand the major differences between the three most common systems: Windows, macOS and GNU/Linux. In this chapter, we'll study each solution, identifying its strengths and limitations, and then making an informed choice that's right for your needs.


### What is an operating system?


An operating system is a set of central programs that acts as an intermediary between the user, the applications (which are also software) and the hardware, that is, your computer. It is the basic software layer that enables the use of a computer's hardware resources (processor, memory, disks, peripherals, etc.).


In concrete terms, the operating system receives, processes and then responds to requests from your software, using the computer's resources as efficiently as possible. It manages the simultaneous execution of several programs, controls the components of the PC, manages connections, allows file management, and ensures data security through authorization and authentication mechanisms.


![Layer diagram: the user, the applications, the operating system (Windows, macOS, Linux) in orange, then the computer, linked by arrows](assets/fr/001.webp)


Without an operating system, each software program would have to include its own way of communicating with the hardware, making interaction between different programs almost impossible. Its role is therefore essential.


That's exactly how early computers operated. The very first operating system, GM-NAA I/O, didn't appear until 1956.  It brought in batch processing, which automated task management. The 1960s saw the appearance of multi-programming and time-sharing with CTSS (1961) and Multics (1969), which allowed several users to interact simultaneously with the same system. Then, in the 1970s, the invention of Unix revolutionized computing with its portability, multitasking management and simplicity.


![Timeline of operating systems from GM-NAA I/O in 1956 through CTSS, Multics, Unix, MS-DOS, Windows, Mac OS X and Ubuntu to Windows 11 in 2021](assets/fr/004.webp)


### The main operating systems and their market shares


Today, the operating system market is dominated by three major families: **Windows, MacOS and GNU/Linux**.


According to current statistics, Windows still holds the majority of installations on personal computers, with a market share of around 71%. This dominance is because of a combination of historical, economic and technical factors:



- Since the 1990s, Windows has been installed by default on the majority of computers sold, generating massive familiarity among the public. Microsoft quickly established a large number of OEM agreements (contracts by which PC manufacturers pre-install Windows), thus creating an inertia that is difficult to curb.



- Although this trend is evolving slowly, Windows established itself as the standard in the professional world very early on. Apart from specific sectors like tech, almost all businesses still run on Windows-based computers.



- The broad user base has encouraged developers to prioritize creating their software for Windows, in order to reach the most people. In return, the growing pool of application ecosystem attracts new users, creating a virtuous circle.



- Finally, this dominance is also reinforced by the perceived image of competing systems: Linux is often considered too technical for the general public (and remains unknown to the majority), while macOS, linked exclusively to Apple products, is often perceived as expensive.


macOS, meanwhile, has a market share of around 16%, and is generally chosen for its optimal integration with Apple hardware. The choice of this operating system has been reinforced in recent years by the performance of Macs, thanks to the introduction of Apple Silicon chips. This major turning point marked the abandonment of Intel x86 processors in favor of ARM architecture, which is more efficient in terms of performance and energy consumption.


Linux remains a minority on personal computers (around 4%), but dominates servers (around 63%) and supercomputers (100%), thanks to its stability and performance.


![Pie chart of desktop OS market share: Windows 71%, macOS 15.6%, Linux 4.3%, Chrome OS 1.8% and others 7.3%](assets/fr/002.webp "Source April 2025: StatCounter Global Stats - OS Market Share")


Linux is also massively integrated into embedded devices such as routers, connected TVs, smartphones (Android is based on a Linux kernel) and even in the automotive industry. Windows maintains a strong presence in business, while macOS is favored by professionals in certain fields.



→ **Important:** The kernel is the central component of the operating system: it manages access to hardware (processor, memory, peripherals), arbitrates the simultaneous execution of processes, enforces security policies and offers a uniform interface to programs that masks the complexity of electronic circuits. In other words, it acts as a bridge between the software environment (libraries, drivers, shells, services, administration tools, graphical Interface, etc.) and the hardware.


### Windows: ease of use and compatibility


Windows is a proprietary operating system developed by Microsoft. It is installed on most of the personal computers in the world. Historically, it was appreciated for being easy to use and intuitive Interface. However, that advantage is questionable now: the Interface of macOS is also very accessible, and many Linux distributions have a Interface suitable for the general public (we'll return to this in the following chapters).


For inexperienced users or those with limited needs (office work, multimedia, web browsing), Windows can be a simple entry point, benefiting from extensive documentation and fast learning curve. But in reality, the only field in which Windows clearly outperforms macOS and Linux is video games.


![Xbox Game Pass and Windows 11 banner over game covers such as Halo Infinite and Forza Horizon 5: video games, Windows’ strong point](assets/fr/005.webp)


One of Windows' key strengths is the richness of its software ecosystem: almost all commercial programs (office suites, professional software, video games and hardware drivers) are compatible with Windows. For users looking for a ready-to-use solution with minimal configuration, this can be a logical choice.


However, this accessibility comes with a cost. Windows is a proprietary, centralized system with no public source code. No independent verification is possible, which presents clear limitations in terms of transparency and security. Furthermore, data collection (telemetry) is widespread in Windows and often activated by default, without any real informed consent or possibility of control.


In terms of security, Windows is a prime target for malware. Its popularity and certain historical structural flaws partly explain this situation. Efforts have certainly been made in recent years (notably with Windows Defender and UAC), but overall it remains designed more for ease of use than resilience and user control.


![Windows Defender logo, a blue shield split into four panes: the antivirus built into Windows](assets/fr/007.webp)


In my opinion, Windows occupies an unasserted central position: it can be secure, but less than Linux and macOS; it allows a certain amount of control, but much less than Linux; it is neither as powerful as macOS, nor as simple as Chrome OS or some beginner-friendly Linux systems. It's average in all aspects, without being truly bad in any area (except privacy, by default).


![Windows 11 logo](assets/fr/006.webp)


When it comes to digital sovereignty and technical mastery, Windows quickly shows its limitations. Its model is based on an unbalanced relationship between the user and the publisher, to the benefit of the latter. For those who deeply want to understand, personalize and secure their computer, it's not a very suitable operating system.That is why, we won't dwell further on Windows in SCU202.


### macOS: integration and optimization


macOS is the operating system developed by Apple for its Mac computers.It is a system that inherits from Unix, via the NeXTSTEP system, which was acquired by Apple in 1997. macOS is based on a kernel called "*XNU*", which combines elements of BSD (*Berkeley Software Distribution*) and a Mach microkernel.


![NeXT cube logo next to a NeXTSTEP desktop with its file viewer and mail windows: the system macOS inherits from](assets/fr/008.webp)


This solid foundation provides good stability, efficient resource management and a relatively secure architecture by default. Added to this is a particularly polished graphical interface, designed for a smooth user experience.


![Family tree from Unix (1969) through BSD, Mach, NeXTSTEP and OPENSTEP to Darwin/XNU (1999) and Mac OS X 10.0 (2001): macOS’s Unix roots](assets/fr/003.webp)


One of the major strengths of macOS lies in the vertical integration of hardware and software. Apple controls the entire chain, from processor design to the smallest details of interface. The result is a generally reliable system, with few hardware bugs and optimized for performance.


However, this integration has the disadvantage of being increasingly locked into the Apple ecosystem. macOS is a partly proprietary system (with mostly closed source code) that only runs on hardwares manufactured by Apple. Users have little control over updates, advanced system configuration options or choice of hardware components. Hardware is difficult to modify or repair, and is often software-locked.


![An iMac, a MacBook Air and a MacBook Pro running macOS apps: Apple’s tight integration of hardware and software](assets/fr/009.webp)


In terms of privacy, although macOS is less intrusive than Windows, it remains tied to a logic of data collection, cloud synchronization and dependence on centralized services. Most of the system's advanced functions rely on a permanent connection to the Apple ecosystem (iCloud, App Store, Siri...), which limits the user's independence.


macOS may suit users who value the performance, stability and comfort of a well-integrated system, without having to dive into the technical details. On the other hand, when it comes to digital sovereignty and control of your IT environment, it's too closed, too dependent on a single company, and not conducive to fine-tuned customization. That's why we won't discuss it further in this SCU202 course.


### GNU/Linux: freedom, control and security


GNU/Linux distinguishes itself strongly from the previous two by its free and open-source model. Unlike Windows or macOS, Linux is not developed by a single company, but by a worldwide community of developers. This community model guarantees transparency, security and flexibility. Linux offers total control to its users, which allows a complete personalization of the work environment. This is particularly interesting for advanced users, developers or those who wish to perfectly master their digital environment.


Linux's main assets are its robustness, stability and high level of security. Being open source, its code can be audited by any user or organization, which greatly limits the risk of malware or backdoors. Linux is very powerful, generally consuming fewer resources than Windows, and is particularly well suitable for modest hardware configurations or intensive use such as computing, server administration or cybersecurity.


![The GNU gnu head and Tux the penguin: the two halves of GNU/Linux](assets/fr/010.webp)


However, Linux also presents a certain complexity for beginners. The large number of Linux available distributions can be confusing for uninitiated users. Similarly, the initial handling of the system, although simplified by some distributions, may require some prior learning to master it properly, particularly in view of the regular use of the terminal (command line). And that's just what this first part of the SCU202 course is all about!


### Which operating system should you choose?


Your choice will depend primarily on your needs and expectations:


- If you're looking for simplicity, extensive hardware and software compatibility (especially for video games), as well as general-purpose use, Windows may be a good option. However, you need to be aware of its limitations in terms of performance, security and privacy;
- If you're looking for optimal integration between your hardware and your system, a refined and user-friendly interface and relatively good security without the need for advanced configuration, and you already own or wish to adopt the Apple ecosystem, macOS is a natural fit;
- Finally, if you're looking for security, stability and performance above all and you also want to deeply control your digital environment, while being ready to invest time in learning how to use your operating system, Linux is an excellent option, especially in a context where technical autonomy and digital sovereignty are priorities.


In the next chapters of this section on operating systems, I'll be taking you deeper into Linux, precisely because it enables this increased control over your personal digital environment.


## The origins of GNU/Linux

<chapterId>9dbf749d-daae-493b-ab96-93a322df011d</chapterId>


Before looking at GNU/Linux distributions and the place this system occupies in contemporary computing, it's important to trace its origins in order to understand what it represents. In this chapter, we look back at the historical, philosophical and technical roots of GNU/Linux, through the legacy of Unix, the genesis of the GNU project, the creation of the Linux kernel and the emergence of the free software movement.


### The Unix legacy


The birth of Linux cannot be understood without mentioning its direct ancestor: Unix. Created in the late 1960s and early 1970s by Ken Thompson, Dennis Ritchie and their colleagues at AT&T Bell Labs, Unix marked a major turning point in the history of operating systems. Initially developed in *Assembler*, then rewritten in *C* by Dennis Ritchie in 1973, Unix laid the foundations for a radically new OS model based on modularity and simplicity.


![Black and white photo of Ken Thompson and Dennis Ritchie, the creators of Unix at AT&T Bell Labs](assets/fr/011.webp)


This approach is reflected in the founding principle articulated by Doug McIlroy:


> Do one thing and do it well.

Unix can be seen as an evolution of, and reaction to, the Multics operating system, whose architecture it adopts. Multics was a project initiated in 1964, the fruit of collaboration between MIT, General Electric and AT&T Bell Laboratories. Ken Thompson and Dennis Ritchie (the creators of UNIX) kept a close eye on the Multics project until 1969, when their company withdrew from development.


It was at this point that Unix emerged, initially named "*UNICS*" for "*UNiplexed Information and Computing Service*", in direct opposition to "*MULTiplexed Information and Computing Service*", the acronym for Multics. This new approach advocates simplicity, modularity and efficiency, in contrast to the excessive complexity of Multics.


From the 1970s onwards, Unix developed in a research context, before being widely distributed in universities from 1975 onwards, not least because of the antitrust restrictions imposed on AT&T. This favored its adoption in many laboratories, such as Berkeley, where the BSD (*Berkeley Software Distribution*) branch was born. At the same time, AT&T began marketing Unix in the 1980s, leading to a proliferation of incompatible proprietary versions (System V, Xenix, SunOS, AIX, Solaris, HP-UX, etc.).


![Unix history diagram from 1969 to 2023: BSD, System V, SunOS, AIX, HP-UX, Solaris, macOS and Linux branches, coloured open, mixed or closed source](assets/fr/012.webp "Source: Unix history-simple, by Eraserhead1, Infinity0 and Sav_vas, image derived from the Unix History diagram by Éric Lévenez, Wikimedia Commons.")


The growing fragmentation between these branches (BSD on the academic side, and System V in particular on the industrial side) created considerable confusion and limited system interoperability. To find a stable, portable, royalty-free equivalent of Unix, the community launched several initiatives, including the GNU project in 1983, followed by the development of the Linux kernel in 1991, which filled the gap left by the absence of a free kernel in the GNU ecosystem. This was the starting point for the GNU/Linux system.


### The GNU Project


The GNU project (a recursive acronym for "*GNU's Not Unix*") was officially announced by Richard Stallman on September 27, 1983, in specialized newsgroups. At the time, Stallman was still working at MIT's Artificial Intelligence Laboratory. In January 1984, he voluntarily resigned from his position to ensure that the code he was about to write could not be claimed by his employer. He then began development of GNU, with the aim of creating a completely free operating system, i.e. one that respected four fundamental freedoms: free execution, free study, free modification and free redistribution.


![The GNU project logo, a drawn gnu head](assets/fr/013.webp)


Beyond its technical aspects, the GNU project is part of a philosophy inherited from the hacker culture of the 1970s: a culture based on knowledge sharing, peer cooperation and free access to source code. Richard Stallman wanted to preserve the spirit of collaboration that dominated the early days of computing, when manufacturers still freely distributed the source code of their systems. The GNU project aims not only to offer a free operating system, but to defend a political and ethical vision of computing: that of knowledge accessible to all, without monopoly or proprietary lock-in. The aim is to prevent users from becoming prisoners of software they can neither understand nor modify, and to promote emancipatory computing.


With this in mind, Stallman founded the *Free Software Foundation* (FSF) in 1985, an organization dedicated to encouraging and promoting the use and creation of free software.


![Free Software Foundation logo, the FSF founded by Richard Stallman in 1985](assets/fr/014.webp)


GNU quickly provides a series of essential tools for its system:


- GCC (C compiler)
- glibc (standard C library)
- coreutils (basic commands)
- Emacs (text editor family)
- bash (command-line interpreter)
- GDB (debugger)


![GCC logo, a gnu breaking out of an egg: the GNU C compiler](assets/fr/018.webp)


Some external bricks are also integrated, such as the X Window System, the TeX composition engine and the Mach microkernel, used with the GNU Hurd server package (together, Mach and Hurd fulfill the same roles as a classic Unix kernel, but in a microkernel + server architecture). This kernel replacement project was ambitious but highly complex. It will never become fully functional, leaving room for the Linux kernel.


![Monolithic kernel versus microkernel: in the first, drivers, file system and scheduler run in kernel space; in the second, servers run in user space](assets/fr/019.webp)


Most of GNU was developed by volunteers, some in their spare time, others funded on an ad hoc basis by companies, universities, or associations. At the end of the 1980s, the FSF began to hire developers to speed up the work. Some companies, such as Cygnus Solutions (later part of Red Hat), played an active role in maintaining and marketing GNU Free Software.


When Linus Torvalds published his Linux kernel in 1991, it fitted in perfectly with the environment already created by GNU, and proved to be far more relevant than the Mach + Hurd kernel. The combination of GNU and Linux made it possible for the first time to have a complete, free and functional operating system: **GNU/Linux**, the practical realization of the project launched by Stallman almost a decade earlier.


### The birth of the Linux kernel


The story of the Linux kernel begins in 1991, with Linus Torvalds, then a computer science student at the University of Helsinki, Finland. Dissatisfied with the limitations of Minix, a minimalist Unix operating system designed by Andrew S. Tanenbaum for educational purposes, Torvalds set about developing his own kernel for his personal computer, simply with the aim of learning by doing. On August 25, 1991, he publicly announced his project on the Usenet forum, modestly stating that it was still rudimentary and experimental. In early 1992, version 0.12 of the project was released under the GNU GPL free license.


![Black and white photo of a young Linus Torvalds typing at his computer, the student who created the Linux kernel in 1991](assets/fr/016.webp)


This kernel, initially named Freax and later renamed Linux (a contraction of "Linus" and "Unix"), soon attracted the attention of other passionate developers. An international community spontaneously sprang up to contribute to the freely accessible source code. Unlike GNU, Linux is initially just a kernel: the software component responsible for managing the machine's hardware resources. Combined with the tools and applications already developed by the GNU project, this kernel finally provides a completely free and functional operating system. This combination is referred to as "GNU/Linux" to emphasize the synergy between the two projects. In common parlance, however, this operating system is generally referred to simply as "Linux".


![Tux, the seated penguin mascot of the Linux kernel](assets/fr/017.webp)


→ ***Tux***: the mascot and logo of the Linux kernel, created in 1996 by Larry Ewing using GIMP software.


### Open source and free software philosophy


As Linux gained in popularity in the 1990s, an ideological debate emerged around the terms "free software" and "open source", not least because of the double meaning of the term "*free*".


While Richard Stallman and the FSF strongly advocate the idea of free software based on ethical principles ("*free as in freedom*"), other players favor a more pragmatic, engineering-oriented approach focused on the transparency and technical efficiency of the open model. In 1998, the Open Source Initiative (OSI) was created, introducing the term "open source" in order to appeal more to the corporate sector, emphasizing economic and technical benefits rather than ideological considerations.


Richard Stallman openly criticizes the use of the term "open source", deeming it too neutral, even depoliticized. He insists on the term "free software" to emphasize that the central issue is not technical, but social: that of users' freedom.


![Richard Stallman holding a sign reading “With Free Software You Have FREEDOM!”](assets/fr/015.webp "Source: Nathaniel Welch")


The distinction between the two terms therefore lies in the underlying motivation: the free software movement primarily promotes a philosophy of individual and collective freedom with regard to software, while open source primarily values technical efficiency, transparency and collaboration as the means to a better product.


Despite their philosophical differences, these two currents share common values such as transparency, source code auditability, vendor independence, and the ability of end users to understand, modify and improve their software tools. Even today, these distinctions regularly fuel debate and reflection within technical communities, notably Bitcoin.


### Cultural and social impact


GNU and Linux are not just a technical success story: their cultural and social impact is just as important. Their initial spread was mainly via the Internet, through technical forums and mailing lists, then rapidly through distributions, i.e. pre-configured assemblies of software around the Linux kernel. As early as 1993, pioneering distributions such as Slackware and Debian were created to make the GNU/Linux operating system more accessible to a wider public.


This community-based, open and collaborative approach enables Linux to evolve rapidly, in a decentralized and participative way. Every user can contribute to the project, whether by coding, documenting or testing. This massive collaborative dynamic represents a major social innovation in the world of computing.


As we saw in the previous chapter, Linux's legacy today extends far beyond simple personal computers: it dominates the Internet server market, powers supercomputers, forms the technical basis of the Android system that powers billions of smartphones worldwide, and is even at the heart of countless everyday electronic devices (routers, smart TVs, connected objects, etc.).


GNU/Linux is much more than just an operating system: it's a philosophy, a technological, cultural and social approach founded on openness, collaboration and digital freedom. These values continue to profoundly influence the way we conceive, use and share technologies today.


In the light of this technical heritage, it's now possible to examine in concrete terms how these principles materialize in today's personal computer ecosystem. To this end, we're going to explore the vast landscape of Linux (or GNU/Linux) distributions, to understand their evolution and use cases, and to help you choose the one that best suits your needs.


## Overview of Linux distributions

<chapterId>868f44d7-69ce-4493-b65e-daff00f3eb54</chapterId>


A Linux distribution (often abbreviated "*distro*") is a complete operating system built from the Linux kernel (and often with elements of GNU), plus a coherent set of software, libraries, initialization scripts and management tools, to form a ready-to-use environment. A Linux distribution is therefore not limited to the kernel, but represents a comprehensive integration of the software components needed to run and use a computer (or any other computing device).


Each Linux distribution includes :


- the **Linux kernel**, which communicates with the hardware and manages system resources (CPU, memory, disks, etc.)
- a **bootloader**, such as *GRUB*, to boot the system
- an **initialization system** that allows services to be launched at boot time: *systemd*, *OpenRC*, *SysV init*, or *runit* depending on the distribution's philosophical choices
- a **package management system**, which lets you install, update and remove software. The most common are *APT* (Debian, Ubuntu), *RPM/DNF* (Fedora, RHEL), *Pacman* (Arch), *Zypper* (openSUSE) or *APK* (Alpine)
- online **software repositories**, which centralize validated versions of available applications
- a **set of system tools** (shell, editors, compilers, network interfaces, etc.) and often a preconfigured desktop environment (*GNOME*, *KDE Plasma*, *XFCE*, etc.)
- configuration scripts, documentation and, in some cases, support services


![Diagram of a Linux distribution: the Linux kernel between free and commercial software, plus distribution-specific software, user manuals and support](assets/fr/050.webp)


This assembly work is specific to each distribution, which selects its components according to its philosophy (simplicity, lightness, security, stability, innovation, etc.), its target audiences (beginners, businesses, servers, workstations, embedded machines, ec.) and its development cycle (*rolling release* or *stable*). For example, Arch Linux focuses on structural simplicity and technical transparency, while Ubuntu concentrates on user experience and mainstream compatibility (but we'll come back to this in the final section of this chapter).


→ **Note:** A *rolling release* distribution integrates the latest software versions as soon as they become available, resulting in a constantly up-to-date but potentially less stable system. Conversely, a *stable* distribution sends software versions when a major version is released, guaranteeing greater reliability at the expense of novelty.


The existence of distributions enables users to benefit from a ready-to-use Linux system, without having to manually rebuild each software component. This represents a huge gain in terms of time, consistency and security. Also, in terms of architecture, distributions take advantage of the hardware abstraction layer provided by the Linux kernel. This layer enables the operating system to be compatible with a wide range of different hardware, without the need to adapt software to each specific component. This modularity also makes it easy to modify or replace system components without having to rebuild the whole system.


Understanding the differences between Linux distributions is therefore an important step in choosing the right one for your needs, skills and requirements. That's what we'll be looking at in this chapter.


### Historical origins of Linux distributions


The first Linux distributions appeared in the immediate wake of Linus Torvalds' publication of the Linux kernel in September 1991. At the time, Linux was just a kernel: to obtain a complete system, users had to manually assemble the various components required (often taken from the GNU project), which required a high level of technical expertise. Installing the system means compiling the kernel yourself, configuring partitions, choosing tools, managing software dependencies... In short, a complex process, reserved for the initiated.


To make Linux more accessible, several projects are rapidly emerging, with the idea of assembling a ready-to-use system from the Linux kernel and a coherent set of software tools.


These early efforts marked the birth of Linux distributions:



- **February 1992: MCC Interim Linux**


Developed at the University of Manchester, MCC Interim Linux is considered the very first Linux distribution. Its aim is to simplify system installation on a standard PC. It comes in the form of a few floppy disks and contains a minimal set of tools to get Linux up and running quickly.



- **May 1992: Softlanding Linux System (SLS)**


The SLS distribution is the very first to offer a more complete installation with a windowing system (X Window), shell, compiler and other preconfigured tools. Its aim is to provide a Unix-like system that can be used by the general public.


![Softlanding Linux System (SLS) MESH shell from 1994: a two-pane file manager listing the root directories with their permissions](assets/fr/049.webp)


In its early days, SLS was a great success, but users soon voiced criticism of its instability and certain maintenance decisions. This prompted several developers to launch parallel projects, either to improve SLS or to replace it. Thus began the great tree of Linux distributions and their segmentation into families.


SLS no longer exists. Its last known version dates back to late 1994.



- **July 1993: Slackware**


Patrick Volkerding launched Slackware somewhat by accident, fixing and improving bugs in SLS as part of a school project at Minnesota State University. Through numerous modifications and optimizations, his modified version of SLS eventually became a truly independent Linux distribution, likely to appeal to the public disappointed by SLS's limitations. After obtaining the approval of his university, he published the first version of his distribution under the name Slackware on July 17, 1993.


![Patrick Volkerding, creator of Slackware, standing at a Slackware Linux exhibition booth decorated with Tux](assets/fr/048.webp)


Slackware quickly became the most widely used Linux distribution in the 1990s. Its simple architecture, configuration shell scripts, respect for Unix standards and lack of abstraction made it a benchmark for advanced users looking for a minimalist, transparent system.


Slackware is still maintained today, making it the oldest Linux distribution still in use. It is also at the origin of numerous derivative distributions, forming the first large family of Linux distributions: Slackware.



- **August 1993: Debian**


Around the same time, Ian Murdock launched the Debian distribution, in a spirit very different from the practices of the time, notably those embodied by distributions like SLS, often maintained by a single person. Murdock conceived Debian as a structured community project, developed in an open way, in the spirit of free software and the GNU project. Unlike many other Linux distributions, Debian is a non-commercial distribution.


![Photo of Ian Murdock, founder of Debian](assets/fr/047.webp "Ian Murdock. Source: Ilya Schurov CC BY-SA 2.0.")


From a technical point of view, Debian distinguished itself from the outset by the quality of its packaging system, the traceability of updates, and above all by the introduction of a high-performance package manager, *dpkg*, quickly supplemented by *APT* in 1998, which enables automated and reliable management of software dependencies.


![Old Debian desktop: the Debian website in the Iceweasel browser, with mutt mail and vim terminal windows on top](assets/fr/046.webp "Debian 1.3 (1997). Source: The Linux Distribution Archive")


Early on, the project formalized its ethical commitments with the publication of the *Debian Social Contract* and the Debian Free Software Guidelines (DFSG), to establish a clear charter on code freedom and transparency. Sponsored for a time by the Free Software Foundation, Debian then became legally independent by founding the non-profit organization Software in the Public Interest (SPI) in 1997.


Debian thus became one of the technical and ideological pillars of the GNU/Linux world, a foundation from which dozens of major distributions were born, including Ubuntu, Linux Mint, Kali Linux and Raspberry Pi OS.



- **1994: Red Hat Linux**


Marc Ewing published the first version of Red Hat Linux in 1994. This marked the birth of a distribution that would play a central role in the professionalization of Linux. Fascinated by the Unix universe, Ewing created a structured, accessible version of Linux, incorporating an important tool: the *Red Hat Package Manager* (RPM), which standardized the format of software packages and facilitated their installation, updating and removal, particularly in professional environments. This format would become a widely adopted standard.


In 1995, Bob Young, founder of the ACC Corporation specializing in Linux software accessories, bought out Marc Ewing's company. The merger of the two entities gave birth to Red Hat Software. Together, they developed an original business model: the distribution of open-source software coupled with support and certification services for businesses. This business model became a benchmark, and can be found in many of the projects in the Bitcoin ecosystem.


![Bob Young and Marc Ewing, the founders of Red Hat Software, both wearing a red fedora](assets/fr/045.webp "Bob Young and Marc Ewing. Photographer: Candice C Cusic/AP")


In 2003, Red Hat made a strategic split: the community branch became Fedora, an innovation laboratory with a rapid development cycle, while the commercial branch was transformed into Red Hat Enterprise Linux (RHEL), a certified, stable, long-term distribution designed for business-critical infrastructures. Since then, Fedora has been used as a testbed for technologies that will later be more rigorously integrated into RHEL. With this organization, Red Hat has succeeded in reconciling community agility and industrial rigor.


These pioneering distributions established today's major Linux families, each of which has developed its own technical and philosophical approach.


### Today's major Linux distribution families


#### The Debian family


This family is built around the APT package manager and the `.deb` package format. Debian stands out for its rigorous approach to free software and its robust dependency management system.


![Debian logo, the red swirl above the word debian](assets/fr/044.webp)


Ubuntu, derived directly from Debian, popularizes Linux through its ease of installation and use. Ubuntu has many official variants, such as Kubuntu (KDE environment) and Xubuntu (XFCE). Other important Debian-based distributions are Linux Mint (also derived from Ubuntu), Kali Linux (computer security), and Raspberry Pi OS for Raspberry Pi microcomputers.


It's this family that we'll be concentrating on next, as it brings together some of the most consistent and popular Linux distributions for use on personal computers.


#### The Red Hat family


Centered around the RPM format (*Red Hat Package Manager*), this family therefore includes Fedora, the innovative community distribution serving as the technical basis for Red Hat Enterprise Linux (RHEL), a commercial distribution aimed at enterprises and renowned for its long-term stability.


![Red Hat logo, a red fedora with a black band](assets/fr/043.webp)


Several major distributions are directly derived from RHEL, with the aim of offering free and compatible alternatives, without the expense of commercial support. Among them, CentOS long held an important place as a community clone of RHEL, until Red Hat changed its nature in 2020 to CentOS Stream, an intermediate version between Fedora and RHEL. This decision led to the creation of new forks such as AlmaLinux and Rocky Linux.


Other important distributions from this family include Oracle Linux, with specific optimizations for cloud environments, and ClearOS, an SMB-oriented distribution with turnkey server and firewall features.


#### The Arch Linux family


The Arch Linux family is distinguished by a philosophy radically opposed to that of off-the-shelf distributions. They are minimalist, and designed according to the "*KISS*" ("*Keep It Simple, Stupid*") principle. Arch Linux provides a basic, uncluttered system, which the user has to build manually according to his or her needs.


![Arch Linux logo](assets/fr/041.webp)


This approach is based on a *rolling release* model, where packages are updated continuously, without the need to reinstall the system with each major release. The Pacman package manager is fast and lightweight, making it easy to install and update software, and the AUR (*Arch User Repository*), a community repository, provides access to a vast array of unofficial and development packages.

Arch Linux is aimed above all at advanced users who want total control over their environment, while accepting a certain complexity in installation and maintenance. This technical requirement has led to the emergence of several derivative distributions aimed at democratizing its use.

https://planb.academy/tutorials/computer-security/operating-system/arch-linux-7a3dc8a8-629b-4971-bb0d-4eab94f93973

The best-known is Manjaro, which retains Arch's technical base while offering simplified installation, preconfigured desktop environments and a slightly delayed release cycle to stabilize updates.


![Manjaro logo, the Arch-based distribution](assets/fr/042.webp)


#### The Slackware family


Slackware remains faithful to historic Unix principles, with an emphasis on simplicity, transparency and stability. Unlike modern distributions that automate software management, Slackware relies on a `.tgz` package system with no automatic dependency resolution, requiring a good knowledge of its environment and software components.


This minimalist approach, combined with high stability, makes Slackware a distribution favored by experienced users or Unix purists, especially in contexts where predictability and control are important (servers, embedded systems, mission-critical environments, etc.).


![Slackware 15.0 KDE Plasma desktop: the Slackware Package Tool (pkgtool) in Konsole next to the About this System panel](assets/fr/040.webp)


Slackware has spawned a number of derivative distributions, some of which seek to modernize its use while retaining its spirit: Salix, Porteus, Slackel...


Despite a smaller community than Debian or Red Hat, the Slackware family remains a historical and technical reference in the GNU/Linux universe.


#### The Gentoo family


Initially released in 1999 as Enoch Linux, Gentoo was created by Daniel Robbins with the aim of designing a highly customizable distribution, with no precompiled binaries, and optimized for the user's hardware. Renamed Gentoo (after the Papuan penguin, one of the fastest penguins), the distribution is based on compiling packages from source, enabling very fine-tuned optimizations thanks to the use of *Portage*, a package management system inspired by BSD ports. Gentoo is aimed at experienced users looking for performance, control and lightness, at the price of longer installation and maintenance times.


![Gentoo logo, a purple and white 3D comma-shaped “g”, for the source-based Gentoo family of distributions](assets/fr/038.webp)


Several derivatives have been created to extend its use: Funtoo, Redcore Linux (Sabayon), Calculate Linux, Pentoo, etc.


Finally, ChromeOS, the operating system developed by Google for its Chromebooks, was originally derived from Gentoo, although it has since departed from it considerably.


![ChromeOS desktop with a Chrome window and the quick settings panel open: Google’s Chromebook system, originally derived from Gentoo](assets/fr/039.webp)


To find out more about the Linux distribution families and visualize the branches of each, I recommend you consult this excellent and very comprehensive diagram on Wikimedia: [*Linux Distribution Timeline*](https://upload.wikimedia.org/wikipedia/commons/1/1b/Linux_Distribution_Timeline.svg).


### Which Linux distribution to choose?


The choice of a Linux distribution depends on your specific needs, your technical level and your intended use. Here's a handy selection of the most widely used or specialized distributions, with their main advantages and disadvantages.


#### General and accessible distribution



- **Ubuntu**:


Developed by Canonical and launched in 2004, Ubuntu is one of the world's most popular distributions. Based on Debian, it offers a regular release cycle, with stable LTS (*Long Term Support*) versions maintained for five years. Ubuntu stands out for its excellent hardware compatibility, large community and abundant documentation, making it a very safe choice for beginners. In fact, we'll be using Ubuntu for the rest of the SCU202 training course, as it's a solid entry point into the world of GNU/Linux. Ubuntu integrates the GNOME desktop environment by default, with a few specific adjustments.


![Ubuntu desktop with its GNOME dock on the left and crown wallpaper, the distribution used for the rest of SCU202](assets/fr/020.webp)


https://planb.academy/tutorials/computer-security/operating-system/ubuntu-78a3be56-5d51-4ec3-8629-0dd27c352ab5


- **Linux Mint**:


Launched in 2006, Linux Mint is a distribution derived from Ubuntu, designed to offer a more intuitive alternative, closer to the ergonomics of Windows. It offers several desktop environments, including Cinnamon, a Fork of GNOME designed specifically by the Mint team, which provides a clear, classic and immediately familiar interface.


https://planb.academy/tutorials/computer-security/operating-system/linux-mint-da44852e-513f-4004-949a-8fde60c1bca5

Mint stands out for its simplicity, the presence by default of multimedia codecs and a well-designed update tool. On the other hand, it relies heavily on Ubuntu's infrastructure, making it dependent on Ubuntu's technical choices (particularly at kernel and repository level). Mint is particularly well-suited to non-technical users, or those who want a ready-to-use system that doesn't require too much learning.


![Linux Mint Cinnamon desktop with the Windows-like bottom-left application menu open on the Office category](assets/fr/021.webp)



- **Zorin OS**:


Created in 2008 by an Irish team, Zorin OS explicitly targets Windows and macOS users looking for a smooth transition to Linux. It is based on Ubuntu LTS and offers a customized interface that can mimic Windows or macOS according to preference.


Installation is smooth, essential software is pre-installed, and the "Lite" version lets you run the system on older machines. Some editions, such as "Pro", are not free (around €50), but the free version is still fully functional. Zorin OS is a good choice for those looking for a visually familiar, well-integrated environment with no manual configuration.


![Zorin OS layout choices: macOS-like, Windows Classic-like, Windows 11-like, ChromeOS-like, GNOME 2-like and Ubuntu-like desktops](assets/fr/022.webp)



- **elementary OS**:

Launched in 2011, elementary OS is an Ubuntu-based distribution that focuses above all on the design and consistency of Interface. Its Pantheon desktop environment, inspired by macOS, is minimalist, elegant and fluid. However, the system remains less customizable than other distributions, and some advanced users may feel limited by Interface's choices and its deliberately locked-down structure. It is well suited to aesthetically sensitive users looking for a simple, coherent system for everyday use.

https://planb.academy/tutorials/computer-security/operating-system/elementary-os-757a20be-22b5-484c-a032-2bdd909860ac


![elementary OS Pantheon desktop on a laptop, with the Applications grid open and a macOS-style dock at the bottom](assets/fr/023.webp)



- **Pop!OS**:


Developed by the American company System76, Pop!OS is also based on Ubuntu. It targets both desktop users and developers, with a modified interface GNOME (and recently an in-house environment called COSMIC). Pop!OS integrates optimizations for NVIDIA GPUs by default, and features a mosaic window management mode. The system remains simple to use, but also offers advanced out-of-the-box functionalities. It is aimed at intermediate users, students or professionals who want an efficient system without having to configure their environment by hand.


![Pop!_OS COSMIC desktop with the application library open on the Utilities folder and a dock at the bottom](assets/fr/024.webp "Source: By Allman - Own work, CC BY-SA 4.0.")


#### Intermediate and high-performance distributions



- **Fedora** (Workstation or KDE Plasma):


Fedora is a Red Hat-backed distribution, oriented towards the latest technologies (Wayland, PipeWire, Flatpak...). It uses the RPM format and the `dnf` package manager. Its rapid release cycle means that your system is always up to date, but you'll need to keep up with regular updates. It's an ideal distribution for developers or technical users looking for a modern system.


![Fedora KDE Plasma desktop playing music in Elisa and a Blender open movie in the Haruna video player](assets/fr/025.webp)

https://planb.academy/tutorials/computer-security/operating-system/fedora-8c17b6ca-5acb-4825-a069-4474375534b0

- **openSUSE** (Tumbleweed or Leap):


openSUSE is available as a rolling release or stable distribution. It features the YaST tool for system configuration, and allows versatile use with several graphical environments. It requires a little more experience, but remains robust for everyday use.


![openSUSE Leap 15.5 Plasma desktop showing the “Ahoy, this is openSUSE” welcome window with Basics and Support buttons](assets/fr/026.webp)



- **Debian**:


Debian exists in several branches, including *Stable* (very reliable, but older software) and *Testing* (more up-to-date, but slightly less proven). It uses `apt` and is known for its rigor, free philosophy and high compatibility. Debian is a good choice for users looking for stability, system administrators...


![Debian 12 GNOME activities overview: Firefox on debian.org and a terminal showing neofetch system information](assets/fr/027.webp)

https://planb.academy/tutorials/computer-security/operating-system/debian-d09a57ec-8372-40ca-bcff-499415209e1f

- **Manjaro**:


Based on Arch, Manjaro makes Arch Linux accessible. This distribution offers graphical installation, in-house tools and good hardware support. Updates are deferred for greater stability. Manjaro is suitable for intermediate users looking for a modern Arch Linux distribution, without having to configure everything manually.


![Manjaro KDE Plasma desktop with the application launcher open and Konsole showing neofetch for Manjaro Linux](assets/fr/028.webp)



- **Arch Linux**:


Arch Linux is a minimalist, continuously updatable distribution, delivered without an interface or superfluous software. It requires manual installation, but offers total control and excellent documentation (Arch Wiki). This distribution is recommended for advanced users who want to master everything.


![Minimal Arch Linux desktop with the i3 window manager: a single terminal showing neofetch over a misty forest wallpaper](assets/fr/029.webp)


https://planb.academy/tutorials/computer-security/operating-system/arch-linux-7a3dc8a8-629b-4971-bb0d-4eab94f93973

#### Specialized distribution

- **Kali Linux**:

Kali Linux is a Debian-based distribution designed for penetration testing and security auditing. It includes hundreds of pentest tools. This distribution is not really suitable as a main system for everyday use.


![Kali Linux desktop with the application menu open on its numbered categories of pentest tools, over the Kali dragon logo](assets/fr/030.webp)



- **Parrot OS**:


Parrot OS is also derived from Debian. It offers an environment for pentesting, offensive security and privacy protection. More versatile than Kali, this distribution is also suitable for light daily use, with pre-integrated security tools.


![Parrot OS desktop running AnonSurf to route traffic through Tor, with the nyx Tor bandwidth monitor in a terminal](assets/fr/031.webp)



- **Tails**:


Tails is a Debian-based, privacy-focused live distribution. Everything passes through the [Tor](https://planb.academy/resources/glossary/tor) network, and nothing is stored between user sessions. It's an ideal distribution for sensitive one-off uses (journalism, activism, [seed](https://planb.academy/resources/glossary/seed) Bitcoin generation...).


https://planb.academy/tutorials/computer-security/operating-system/tails-15108901-f15d-4f7f-a001-b02b1dcd60c8

→ **Note:** A live distribution is a Linux operating system that can be used directly from a USB stick or CD, without installation on the hard disk.


![Tails desktop with the About Tails window and Tor Browser open on its “Explore. Privately.” start page](assets/fr/032.webp)



- **Qubes OS**:


Qubes OS is based on Fedora and uses the Xen virtualization system to compartmentalize usage. Each application runs in an isolated virtual machine. It's a highly secure architecture, but resource-intensive and rather difficult to get to grips with.


![Qubes OS desktop menu listing color-coded qubes (personal, work, vault, disposable, sys-net…), with the work qube’s apps](assets/fr/033.webp)



- **BlackArch**:


BlackArch is a pentest-oriented extension to Arch Linux (like Kali on Debian). It provides over 2800 security tools. It's a very complete distribution, but reserved for advanced users already familiar with the Arch universe, and who need these specialized tools (security researchers, pentesters...).


![BlackArch Linux desktop with its nested menu of tool categories open on bluetooth tools, and Metasploit running in a terminal](assets/fr/034.webp)



- **PureOS**:


PureOS is a Debian-derived distribution developed by Purism, totally free (FSF approval). It focuses on privacy, with free software only and a total absence of proprietary blobs.


![PureOS GNOME desktop with a photo viewer, a web browser on Blender Studio and a music player open](assets/fr/035.webp)



https://planb.academy/tutorials/computer-security/operating-system/pureos-2b6d5fe8-62f8-4a62-b898-4e0530ed408a

- **Raspberry Pi OS**:

Raspberry Pi OS (formerly Raspbian) is a distribution optimized for Raspberry Pi microcomputers. It is based on Debian, with packages recompiled for the ARM architecture. It can be used for educational projects, electronic testing or small personal servers.


![Raspberry Pi OS desktop with the main menu open on Programming tools: BlueJ, Geany, Python 3, Scratch, Thonny…](assets/fr/036.webp)



- **Whonix**:


Whonix combines Debian with the Tor network in a two-VM architecture (gateway + workstation). It's a security-oriented distribution, but dependent on virtualization. Recommended for those who really need privacy.


![Whonix Workstation Xfce desktop with icons for privacy tools: Tor Browser, OnionShare, KeePassXC, Electrum, qTox](assets/fr/037.webp)


https://planb.academy/tutorials/computer-security/operating-system/whonix-06f9172c-2962-412e-9487-b665d8ca9f59

This panorama gives you an overview of the current Linux distribution ecosystem, enabling you to select the distribution best suited to your technical profile and objectives.

In the next chapter of SCU202, we'll take a closer look at the practical Linux environment, starting with the graphical environments that form the basis of your day-to-day interactions with the system.

## Linux desktop environments

<chapterId>ecfac353-a31b-48fb-b2af-2abbeeac5f2b</chapterId>

In a GNU/Linux system, the desktop environment plays one of the most important roles in your user experience. It is the graphical layer that enables interaction with the system, based on familiar visual representations: windows, menus, icons, panels and pre-installed applications.

In this chapter, I'll be exploring the structure and role of a desktop environment, its typical components, the main families available, selection criteria and their integration into the most popular Linux distributions.

### What's an office environment?

A desktop environment (or "*DE*" for *Desktop Environment*) refers to the set of programs that make up the complete graphical interface of an operating system. On Windows and macOS, a single desktop environment is offered by default, integrated into the system, with no possibility of modifying it entirely (only certain shells exist to partially modify the interface). Linux systems, on the other hand, are far more modular, treating the desktop environment as an independent component that can be freely replaced.

In Linux, it's important to clearly distinguish between all the layers: the kernel (which manages interaction with the hardware), the display server (which acts as an intermediary between applications, graphics drivers, and hardware via the kernel), and finally the desktop environment itself, which relies on this infrastructure to deliver a coherent graphical interface to the user. This distinction can sometimes be less clear, as many Linux distributions come with a pre-installed desktop environment that sometimes includes its own Wayland compositor, which then acts as a display server.


![Stack of layers from hardware up: Hardware, Linux Kernel, Desktop Environment (highlighted), Software Packages](assets/fr/052.webp)


### Typical components of an office environment


A desktop environment in a Linux distribution is not a single application, but a coherent set of software components that provide a complete graphical interface for interacting with the operating system. These components are based on several software layers, which are structured as follows:



- **A window manager**: draws window borders, manages their placement, resizing, and transition effects... For example: Mutter (GNOME), KWin (KDE Plasma), Xfwm (Xfce).



- **A file manager**: allows you to navigate through the directory tree, copying, moving, or deleting files visually. Examples: Nautilus (GNOME), Dolphin (KDE), Thunar (Xfce).



- **A configuration center**: this is a set of tools enabling the user to modify system parameters without going through the command line: appearance, wallpaper, user management, network, peripherals...



- **System applets**: these are the little icons and interactive modules in the taskbar (or "panel"), such as sound control, battery level, network connection, clock...



- **A panel or dashboard**: a visible bar, often at the top or bottom of the screen, containing the main menu, system applets, shortcuts, notification zone, etc.



- **A session manager**: runs at startup, displays the login screen and launches the chosen graphical session. For example: GDM (GNOME), SDDM (KDE), LightDM (Xfce).



- **Notification manager**: manages the display of system notifications (messages, alerts, updates, etc.). For example: dunst, Plasma-notifier, xfce4-notifyd.



- **X11 compositor (optional)**: adds visual effects (shadows, transparency, animations) in environments where the window manager doesn't support compositing. For example: compton, picom.



- **A display server**: this is the software that handles communication between the system (via the kernel and graphics drivers) and graphics applications. It displays windows on the screen and manages keyboard and mouse inputs. The display server is often a different component of the desktop environment, but more and more systems are adopting Wayland, a modern protocol where the display server role can be taken over directly by the window manager (e.g. Mutter under GNOME or KWin under KDE). This is then referred to as "Wayland compositing".


All these elements are based on a graphical toolkit, i.e., a software library that provides the basic components for creating graphical interfaces: buttons, menus, text fields... The two main Linux toolkits are:


- GTK (*GIMP Toolkit*): used by GNOME, XFCE, Cinnamon, MATE...
- Qt: used by KDE Plasma, LXQt...


![Logos of GTK (a colored cube) and Qt, the two main graphical toolkits Linux desktop environments are built on](assets/fr/054.webp)


### Overview of the main Linux desktop environments


![Timeline 1996–2012 of desktop environments: GTK side Xfce, GNOME and its forks MATE, Cinnamon, Unity, plus LXDE; Qt side KDE and LXQt](assets/fr/053.webp)


#### GNOME


Launched in 1997 and first published in 1999, GNOME ("*GNU Network Object Model Environment*") is based on the GTK library and aims to minimize friction between the user and interface through a very simple organization. Since GNOME 3, its core, GNOME Shell, has abandoned the traditional metaphor of the icon-covered desktop: instead of juggling several simultaneously visible workspaces, users switch to a single activity selector where they manage windows, virtual desktops, and application launchers.


![GNOME logo beside a laptop showing the GNOME Shell activities overview with open windows and the dock](assets/fr/051.webp)


Technically, the Mutter compositor combines window management and the Wayland stack, while remaining X11-compatible thanks to XWayland. By default, the environment provides Nautilus for file browsing, GNOME Terminal for the command line, and a centralized settings panel. GNOME's customization options are inherently limited.


This is the default environment for Fedora Workstation, Ubuntu and many other desktop-oriented distributions.


#### KDE Plasma


The KDE project was launched in 1996, with the first version of its desktop environment released in 1998. In 2014, a distinction was made between the desktop environment and the other components of the project. The desktop environment was then named "Plasma".


KDE Plasma is based on Qt 6, a cross-platform C++ framework, and on KDE Frameworks, a modular collection of libraries facilitating the development of integrated applications. Its window manager, KWin, also acts as a complete Wayland compositor: it handles visual effects (blur, transparency, transitions), screen splitting with GPU acceleration, and multi-touch gestures via libinput.


![KDE Plasma desktop with the Dolphin file manager and its About KDE window featuring the Konqi dragon mascot](assets/fr/055.webp)


One of the distinguishing points of KDE Plasma is its unified configuration center, which exposes a graphical interface for virtually all settings: virtual desktop behavior, global shortcuts, animation smoothness, power management, network configuration, window border appearance... No text configuration files need to be manually edited, making the desktop environment easy to customize.


KDE Plasma is used in many distributions, including Kubuntu, openSUSE Tumbleweed, Fedora KDE Spin and Manjaro KDE.


#### Xfce


Xfce is a free, open-source desktop environment created in 1996 by Olivier Fourdan. Its initial objective, which is still valid today, was to provide a simple, light and fast alternative to heavier desktop environments such as GNOME or KDE. Technically, Xfce is based on the GTK toolkit, which brings it closer to GNOME in certain respects, but also sets it apart in its philosophy.


Xfce takes a traditional graphical interface approach, featuring an icon-driven desktop, application menu, taskbar, and configurable panels. The whole package is designed to be resource-efficient, both in terms of RAM and processor power. This makes it an ideal solution for older, less powerful computers, or simply for users looking for a fluid, stable and responsive system.


![Xfce desktop with the Thunar file manager, Task Manager and xfce4-terminal open, the Xfce mouse on the wallpaper](assets/fr/056.webp)


#### LXQt


LXQt is a lightweight desktop environment designed to deliver a full graphical interface while consuming minimal system resources. It is particularly suited to older or less powerful machines.


LXQt is the result of the 2013 merger of two separate projects: LXDE (originally developed with the GTK+ library) and Razor-qt (a similar Qt-based environment). This merger gave birth to LXQt, with the aim of unifying efforts while benefiting from the power and modernity of the Qt framework, better suited to the evolution of Linux systems than GTK+ 2, used by LXDE.


![LXQt desktop with the PCManFM-Qt file manager, the LXQt Appearance Configuration and the About LXQt window](assets/fr/057.webp)


#### Cinnamon


Cinnamon is a modern desktop environment developed and maintained by the Linux Mint distribution team. It was launched in 2011 as a direct response to the radical changes introduced by GNOME 3, deemed too disruptive by some in the community.


Initially, Cinnamon was a simple fork of GNOME Shell, but it gradually freed itself from GNOME to become a full-fledged desktop environment, while continuing to rely on GTK libraries (notably GTK 3).


Its main objective is to offer a classic, intuitive interface, in the continuity of GNOME 2 and Windows: a bottom-left applications menu, a taskbar, a notification zone, and a manageable desktop. This conservative approach is particularly interesting for novice users or those coming from Windows, who will quickly find their bearings.


![Linux Mint 22 Cinnamon desktop with the System Info window and Firefox open on Wikipedia, and a bottom panel](assets/fr/058.webp)


#### MATE


MATE is a fork of GNOME 2, launched in 2011, following the arrival of GNOME 3 and its radically different interface (GNOME Shell). MATE was born of the desire to preserve the classic approach of the GNOME 2 environment, while maintaining and modernizing it.


Technically, MATE is based on the GTK 3 libraries (after having used GTK 2 for a long time), and maintains a modular structure: file manager (Caja), control panel, terminal, text editor... All these components are forks of GNOME 2 tools, continually updated to remain compatible with modern systems.


Its interface is based on traditional desktop logic: one or two panels (menu, quick launch areas, clock, notification areas), a desktop with icons, and a floating window organization.


![MATE desktop with top and bottom panels, icons on the desktop, the Pluma text editor and the Desktop User Guide open](assets/fr/059.webp)


### Selection criteria


Choosing your GNU/Linux desktop environment is no trivial matter: it determines the user experience, system performance, and software compatibility. Each DE is based on technical choices (libraries, architecture, window manager...) that influence its appearance, behavior, performance, and even hardware requirements. Here are the main criteria to consider when making an informed choice.


#### Hardware performance


Every desktop environment has a different resource footprint. This is measured in terms of RAM consumption, CPU usage, and start-up time:


- On older or less powerful machines (single-core CPU, less than 2 GB RAM...), I recommend very lightweight environments such as LXQt, LXDE or Xfce. They offer a full graphical interface, but without visual effects or heavy dependencies;
- Intermediate environments, such as MATE or Cinnamon, require slightly more recent hardware (4 to 6 GB RAM recommended), but remain reasonable;
- Modern, rich environments like GNOME or KDE Plasma are very complete, but require more resources, especially if graphical effects are enabled. They are suitable for recent machines.


#### Aesthetic and ergonomic preferences


Each DE offers a distinct interface philosophy:


- GNOME favors simplicity of use, with a streamlined interface, with no classic desktop or icons, and a productivity-oriented workflow that can be disconcerting for beginners
- KDE Plasma is extremely customizable, right down to the smallest detail. It features a modern look, animations, and a default interface that's closer to Windows
- Cinnamon and MATE offer a classic experience: bottom-left menu, taskbar, desktop icons. Cinnamon is more visually modern, MATE lighter
- Xfce and LXQt aim for simplicity and performance, with a more restrained yet configurable aesthetic


#### Intended use


The main use of the computer will also influence your choice:


- For office and multimedia use, all environments are suitable
- For a development workstation, preferences vary: some developers appreciate the sobriety of Xfce, others prefer the integration tools offered by KDE
- For embedded or server applications with a minimal interface, or on very old machines, LXQt, LXDE or Xfce are often the only viable choices


#### Compatibility with the chosen distribution


Every GNU/Linux distribution favors a default desktop environment, which is often better integrated, better tested, comes with dedicated tools, and is installed by default. It's always possible to install another desktop environment, but this can lead to software duplication, configuration conflicts, or a less consistent user experience. Your choice of desktop environment may therefore be influenced by that of your Linux distribution, or, conversely, your preference for a specific desktop environment may guide your choice of distribution.


Please note that some distributions, whether maintained by the project team or by external contributors, include a desktop environment different from the default one (e.g. Kubuntu, Lubuntu, Xubuntu...).


Here are the desktop environments of the main distributions:



- Ubuntu → GNOME



- Kubuntu → KDE Plasma



- Xubuntu → Xfce



- Lubuntu → LXQt



- Linux Mint → Cinnamon (main edition), but also MATE and Xfce



- Fedora → GNOME (main edition), but offers several official Spins:
 - Fedora KDE Spin → KDE Plasma
 - Fedora Xfce Spin → Xfce
 - Fedora LXQt Spin → LXQt
 - Fedora Cinnamon Spin → Cinnamon
 - Fedora MATE-Compiz Spin → MATE
 - Fedora SoaS, i3, etc. → specific environments



- Debian → GNOME (default), choice of KDE, Xfce, LXQt, Cinnamon, MATE during installation



- Manjaro → KDE Plasma, GNOME or Xfce depending on edition; community editions available with Cinnamon, MATE, LXQt, i3, etc.



- Zorin OS → Zorin Desktop, based on GNOME (Core version) and Xfce (Lite version)



- elementary OS → Pantheon, elementary's own GTK-based environment



- Pop! OS → GNOME modified with interface COSMIC, soon to be replaced by a Rust version



- openSUSE → choose at installation between KDE Plasma (most integrated edition), GNOME, Xfce, MATE, etc.



- Arch Linux → does not provide a default environment, so you need to install the one of your choice



- Kali Linux → Xfce (default since 2019), also offers KDE, GNOME, i3, MATE, etc.



- Parrot OS → MATE (default), alternative version with KDE Plasma



- Tails → GNOME



- Qubes OS → Xfce



- BlackArch → i3 window manager (not a complete desktop environment)



- PureOS → GNOME



- Whonix → KDE Plasma (main version), alternative available with Xfce


In conclusion, there is no single best desktop environment, only the one that best suits your equipment, uses, and preferences. It's even common to test several DEs before finding the one that offers the right compromise between aesthetics, ergonomics, and performance.


This chapter will have given you a better understanding of what a desktop environment is, its key components, the differences between the main solutions available, and the important criteria for making your choice. In the next chapter, you'll be able to take your first steps with Ubuntu, a versatile distribution for the general public.


## Getting started with Ubuntu: everything you need to know

<chapterId>7cea476d-f759-4c7e-8ca5-8b35bc79c682</chapterId>


Today, Ubuntu is one of the most accessible gateways to GNU/Linux: a polished GNOME environment, extensive repositories, responsive security updates and a large community. That's why I've chosen to present this distribution.


However, mastering your desktop installation requires an understanding of the fundamental mechanisms of the system: package management, command line, basic security, and daily best practices. In this chapter, I'll take you step by step, from initial configuration to the installation of productivity and development tools, to ensure you have a complete, secure, and efficient desktop.


### Installing the Ubuntu distribution


Before you can use Ubuntu, you need to install it on your machine. This step may seem daunting if you've never done it before, but these days it's very easy to do.


Several scenarios are possible, depending on the state of your current computer:


- If you have a computer with Windows pre-installed, you can either install Ubuntu alongside Windows (*"dual boot"*), or replace your current system entirely If you opt for *dual boot*, you can select which operating system to launch at each boot. This is the solution of choice if you simply want to test Ubuntu while retaining access to Windows
- If you have a new machine without an operating system, you can install Ubuntu directly as the main system


In all cases, the installation process follows the same technical principles, which we're about to discover.


#### Download Ubuntu


The Ubuntu installation file comes in the form of an ISO image, a file containing everything you need to boot and install the system. To get it, [go to the official website](https://ubuntu.com/download/desktop).


![Ubuntu website Download Ubuntu Desktop page offering Ubuntu 24.04.2 LTS with a green Download button](assets/fr/060.webp)


There are 2 versions of Ubuntu Desktop:


- LTS (*Long Term Support*)
- Latest version


The main difference between an LTS version and a non-LTS version of Ubuntu is the duration of support and stability. An LTS version is supported for 5 years. Conversely, a non-LTS version is only supported for 9 months, so you need to upgrade your system regularly. On the other hand, the latest non-LTS version includes all new features. I recommend the LTS version if you're just starting out, as it's more stable and requires fewer major updates. However, you can opt for the latest non-LTS version if you wish: it will have no impact on the rest of the program.


Simply click on the "*Download*" button to download the Ubuntu ISO image.


#### Create a bootable USB key


To install Ubuntu on your computer, you need to make the ISO image bootable from a USB key. This key will serve as installation media.


Plug in a USB flash drive of at least 8 GB (beware, its contents will be erased), then use a tool like [BalenaEtcher](https://www.balena.io/etcher) to create bootable media from the ISO image. Simply select the ISO file, the USB key, and click on "*Flash*".


![balenaEtcher with the Ubuntu ISO and an 8 GB USB device selected, ready to click Flash! to create the bootable key](assets/fr/061.webp)


#### Boot from USB key


You now need to boot your computer not from the hard disk, but from the USB key. Restart your machine and access the boot menu or BIOS/UEFI. This is usually done by pressing a key just after booting your computer (often `F2`, `F10`, `F12`, `DEL`, `ESC`). Check how to access this menu on your machine.


In the boot menu, select the USB key (it may appear under the key manufacturer's name or as "USB"). Then select "*Try or Install Ubuntu*". The computer will then boot into Ubuntu in "live" mode: this lets you test the system without modifying anything, or launch the installer directly.


#### Initial settings


The installer will suggest:


- choose your language and time zone
- connect to a Wi-Fi network
- choose the type of installation (default or extended) depending on whether you want a minimal system or one with many pre-installed applications
- whether or not to install third-party software (graphics drivers, codecs, etc.)


#### Choose an installation type


Once you've launched Ubuntu, the installation wizard guides you step by step. Follow each step and choose the options that suit you best. The most important step concerns the type of installation. Depending on your situation, there are three possible cases:



- **Installation alongside Windows (*dual boot*)**


If your computer already contains Windows, Ubuntu will automatically detect this installation and suggest a dual-boot setup for the 2 operating systems:


- The installer will reduce the Windows partition to free up space
- Ubuntu will be installed in this free space, with its own partitions
- A boot manager (GRUB) will be installed, allowing you to choose between Windows and Ubuntu each time the computer boots


Choose this option if you want to keep Windows for certain software applications (e.g. video games) while discovering Linux.


To do this properly, I recommend that you first create an unallocated partition on the disk of your choice in Windows, then manually select this partition when installing Ubuntu. To do this, open the Disk Manager in Windows, right-click on the disk in question and select "*Reduce Volume*". Then specify the size you wish to reserve for Ubuntu (I recommend a minimum of 80 GB for comfortable use).



- **Complete replacement of Windows**


If you want to use Ubuntu only, you can choose to erase the disk completely:


- This option deletes all existing data, including Windows
- Ubuntu will then become the only system installed on the machine


Choose this option only if you wish to switch 100% to GNU/Linux. Remember to back up your Windows data before deleting it completely.



- Installation on a blank computer


If your machine contains no system at all, or if you've wiped the disk beforehand, installation proceeds as in the previous case. Ubuntu will install itself as the main system and automatically configure the necessary partitions.


You will then be asked to set up a user account (name, password, machine name). Choose a strong password: it will enable you to log on to the system, install software or change important settings


For more information on the Ubuntu installer, you can also consult this tutorial:


https://planb.academy/tutorials/computer-security/operating-system/ubuntu-78a3be56-5d51-4ec3-8629-0dd27c352ab5

Once installation is complete, remove the USB key when prompted, then reboot. Ubuntu will now be installed and ready to use on your machine.


Congratulations, you now have a complete GNU/Linux system!


![Freshly installed Ubuntu desktop with the dock on the left: the installation is complete](assets/fr/062.webp)


### Initial system configuration


As soon as the installation wizard has finished, log in with the new user and open a terminal:


```bash
Ctrl+Alt+T
```


![Ubuntu desktop with a newly opened terminal waiting at the prompt, as after pressing Ctrl+Alt+T](assets/fr/063.webp)


#### Update


ISO images contain frozen packages several weeks before release, so always synchronize indexes and apply patches first:


```bash
sudo apt update && sudo apt full-upgrade
sudo apt autoremove --purge
```


The first command updates the local list of packages, downloads new versions and installs them; the second cleans up any dependencies no longer required.


→ The `sudo` command executes an action with administrator rights and asks for your password to confirm.


![Ubuntu terminal running sudo apt update && sudo apt full-upgrade, waiting for the sudo password before acting with administrator rights](assets/fr/064.webp)


You can then restart your computer:


```bash
sudo reboot
```


#### Software repositories and channels: understanding where software comes from


Under Ubuntu, software is installed and updated via a system of official repositories. A repository is a server containing thousands of software packages (programs, libraries, drivers...), all organized according to precise rules. These packages are verified, signed and distributed automatically via the `apt` package manager.


Each repository is divided into sections. By default, Ubuntu activates four main sections:


- **main**: free software officially maintained by Canonical. Examples: Firefox, LibreOffice, bash
- **restricted**: non-free software that is essential for the hardware to function properly. Examples: NVIDIA drivers, Wi-Fi firmware, proprietary codecs
- **universe**: free software maintained by the community. Examples: GIMP, Inkscape, Audacity
- **multiverse**: software subject to legal restrictions (patents, non-free licenses). Availability may vary by country. Examples: certain audio/video codecs, Steam


Each component can then be broken down into several channels or branches: `release`, `security`, `updates`, `backports`, etc., corresponding to the nature of the updates.


### First steps on the command line


The graphical interface makes using Ubuntu intuitive, but for certain administration tasks, the terminal remains the most efficient and powerful tool. Under Ubuntu, the default shell is **Bash** (*Bourne Again SHell*), a free shell from the Unix tradition.


Using the terminal allows you to manipulate files directly, configure the system precisely, manage packages, automate tasks or diagnose problems. Here's a selection of the essential commands you'll need to get started.



- Show current directory:


```bash
pwd
```


This command displays the absolute path of the directory you're currently in. Very useful if you want to keep track of your location in the directory tree.


![Ubuntu terminal running pwd, which prints the absolute path of the current directory, the user’s home folder](assets/fr/065.webp)



- List the contents of a directory


```bash
ls -lah
```


This command lists the files and directories in the current directory in a detailed format:


- `-l`: "*long*" mode, which displays permissions, size, user, date...
- `-a`: also displays hidden files (those beginning with a dot).
- `-h`: "*human-readable*", displays sizes in readable format (KB, MB...).


![Ubuntu terminal running ls -lah: detailed list of the home folder with permissions, owner, size, date and hidden dotfiles](assets/fr/066.webp)


Variant:


```bash
lsblk
```


Displays the tree structure of disks and partitions connected to your system. This is very useful for identifying a USB drive, for example.



- Change directory:


```bash
cd /path/to/directory
```


`cd` stands for "*change directory*". This allows you to move around the file tree. For example, with the command `cd Music`, you will be in the `/Music` directory.


![Ubuntu terminal running cd Music: the prompt now shows ~/Music as the current directory](assets/fr/067.webp)



- `cd ~`: returns to the home directory.
- `cd -`: returns to the previous directory.



- Create a directory


To create a new directory inside the current one, use the command:


```bash
mkdir name
```


Simply change "name" to the name of your new directory.


![Ubuntu terminal running mkdir Rock inside Music, and the Files window showing the new Rock folder in Music](assets/fr/068.webp)



- Copy a file:


To copy a file, use the `cp` command, followed by the file name (you must be in the directory where the file is located), then the path to the destination directory.


```bash
cp file.txt destination
```


![Ubuntu terminal running cp file.txt Rock from Music, and the Files window showing file.txt now inside Music/Rock](assets/fr/069.webp)



- Moving or renaming a file:


```bash
mv file.txt /new/directory/
```


The `mv` command allows you to move or rename a file or directory. If you specify a path to another directory after the file name, the file will be moved. If you specify a new name in the same directory, the file will be renamed.


![Ubuntu terminal running mv file.txt to the home Videos folder, and the Files window showing file.txt now in Videos](assets/fr/070.webp)



- Deleting a file or directory:


```bash
rm file.txt
```


Warning: this command does not move files to a recycle bin.


![Ubuntu terminal running cd Videos then rm file.txt, and the Files window showing the Videos folder now empty](assets/fr/071.webp)



- `-r`: recursive deletion (for directories).
- `-f`: forces deletion without confirmation (dangerous).


To avoid errors with this command, I recommend adding a confirmation prompt by default. Simply execute in your terminal:


```bash
echo "alias rm='rm -i'" >> ~/.bashrc
source ~/.bashrc
```


You will be asked to confirm before each deletion.



- Clearing the terminal


To clear the terminal and start with a blank screen, type:


```bash
clear
```



- Execute a command as administrator:


```bash
sudo command
```


The `sudo` keyword (*superuser do*) allows you to temporarily execute a command with *root* (system administrator) privileges. You will be asked for your password to confirm this action. Be careful: never use `sudo` without understanding what the command does.


Tip: to switch to a root shell (administrator session), type:


```bash
sudo -i
```


This opens a full terminal with root privileges. Use with caution and never for extended periods of time.



- View command help:


```bash
man command_name
```


The `man` (*manual*) command opens a command's full documentation. Navigate with the arrow keys and exit with `q`.


Example:


```bash
man cp
```


For a quick summary, use:


```bash
cp --help
```


These initial commands are all you need to perform most basic operations in your terminal. With a little practice, you'll gain autonomy and speed.


In the following sections, we'll take a closer look at how to use the terminal to manage the system, packages, and security tools.


### Package management: APT, Snap and Flatpak


On a GNU/Linux system like Ubuntu, software installation, updating and removal are centralized through package management systems. Unlike Windows, where you download `.exe' or `.msi' files, Ubuntu uses tools like APT, Snap or Flatpak to automate these operations, guaranteeing system consistency.


#### APT: Debian's native method


APT (*Advanced Package Tool*) is Ubuntu's main package manager. It handles packages in `.deb` format, from the official repositories. Each package contains software, dependencies and metadata. Let's look at some basic commands, using the GIMP image editor as an example.


To search the repositories for an available package (you must, of course, replace "gimp" with the name of the desired software):


```bash
apt search gimp
```


![Ubuntu terminal showing apt search gimp results: the gimp package and related ones such as gimp-data and plugins, each with its description](assets/fr/072.webp)


To install the package and all its dependencies:


```bash
sudo apt install gimp
```


![Ubuntu terminal running sudo apt install gimp: APT lists GIMP and its 30 new dependencies, then asks Do you want to continue, answered Y](assets/fr/073.webp)


Once installation is complete, you'll find the executable in Ubuntu's applications menu, located at the bottom left of the interface.


![Ubuntu applications menu after the install: the GNU Image Manipulation Program (GIMP) icon now appears next to Terminal and Utilities](assets/fr/074.webp)


Even simpler: you can also type the name of the software directly into the terminal (in this case, "gimp") to open it.


![Ubuntu desktop with GIMP open, launched by typing gimp in the terminal shown on the right](assets/fr/075.webp)


To remove software, you can use the following command (replacing "gimp" with the name of the software you wish to uninstall):


```bash
sudo apt remove gimp
```


You can also add `--purge` to your command to delete the configuration files associated with the software:


```bash
sudo apt remove --purge gimp
```


![Ubuntu terminal running sudo apt remove --purge gimp: gimp marked for removal, 20 MB to free, waiting for the Y/n confirmation](assets/fr/076.webp)


To update the database of available packages (`update`) and install the latest versions (`upgrade`), you can run the following two commands:


```bash
sudo apt update
sudo apt upgrade
```


![Ubuntu terminal at the end of sudo apt update then sudo apt upgrade: package lists refreshed, 0 upgraded, 1 not upgraded](assets/fr/077.webp)


→ APT is fast, lightweight, and very well integrated into Ubuntu. For all software available in the official repositories, this is the preferred method.


#### Snap: containerized packages from Canonical


Snap is a package format developed by Canonical, designed to be universal, isolated from the main system and self-contained. This means that each snap embeds its own dependencies and runs in a sandboxed environment.


This makes it possible to keep software up to date independently of the system, and works on all Linux distributions that support Snap. On the other hand, it takes longer to start up, can lead to unnecessary stacking of the same dependencies, and desktop integration is sometimes less fluid.


To search for a Snap package in the Snap Store (here for Spotify software):


```bash
snap find spotify
```


![Ubuntu terminal running snap find spotify: a table of Snap Store packages with name, version, publisher and summary, the official spotify first](assets/fr/078.webp)


To install the package:


```bash
sudo snap install spotify
```


Once the installation is complete, you'll find the executable in Ubuntu's applications menu, located at the bottom left of the interface. Or, even simpler: you can type the name of the software directly into the terminal (in this case, "spotify") to open it.


![Ubuntu desktop after sudo snap install spotify: the terminal confirms spotify is installed, and the Spotify app opens on its login screen](assets/fr/079.webp)


To update all installed Snap packages:


```bash
sudo snap refresh
```


To delete an application:


```bash
sudo snap remove spotify
```


![Ubuntu terminal running sudo snap remove spotify, answered by spotify removed](assets/fr/080.webp)


→ Snap applications are installed in the `/var/snap` directory and mounted as separate file systems.


#### Flatpak: a modular alternative


Flatpak is another universal package format, developed by the community (Red Hat, GNOME...). It aims to overcome the limitations of traditional formats, while offering better permissions management than Snap. Each application operates in a sandbox, but with finer granularity of control.


To install Flatpak and its graphical integration:


```bash
sudo apt install flatpak gnome-software-plugin-flatpak
```


To add the main community repository (Flathub):


```bash
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
```


To install an application via Flatpak, use the following command (in this example, to install the VLC software):


```bash
flatpak install flathub org.videolan.VLC
```


![Ubuntu terminal during flatpak install flathub org.videolan.VLC: VLC and its 10 Flathub runtimes downloading, installing 1 of 10](assets/fr/081.webp)


In a nutshell:


| Format       | Origin       | Isolation | Size | Performance | Permission Control |
| ------------ | ------------- | --------- | ------ | ------------ | ------------------- |
| APT / `.deb` | Debian        | ❌         | ✅      | ✅            | 🟡                  |
| Snap         | Canonical     | 🟡        | ❌      | ❌            | 🟡                  |
| Flatpak      | Community     | ✅         | 🟡     | 🟡           | ✅                   |

#### App Center: the graphical installer


Ubuntu includes an application called *App Center*, which serves as a graphical interface for easily searching, installing and uninstalling applications, without using command lines as we've just seen. Technically, App Center acts as an overlay to package managers. It can therefore:


- Install .deb packages using APT
- Install Snap packages from the Snap Store


So the App Center store is not an installation system in its own right, but an interface that brings together and unifies several software sources, with a search engine, descriptive information and beginner-friendly installation buttons.


![Ubuntu App Center on its Explore page: Featured Snaps banner, a search bar and app cards such as Mumble, kolourpaint and CLion](assets/fr/082.webp)


### Maintenance and updates


To ensure the stability and security of your system, Ubuntu automatically applies critical updates via a service called `unattended-upgrades`. This service runs in the background and installs security patches released by the distribution, without your intervention.


#### Check automatic service status


To make sure this mechanism is active:


```bash
sudo systemctl status unattended-upgrades
```


You should see an output indicating that the service is `active (running)`.


![Ubuntu terminal running sudo systemctl status unattended-upgrades: the service is loaded and shown active (running) in green](assets/fr/083.webp)


If this is not the case, you can activate it manually:


```bash
sudo systemctl enable --now unattended-upgrades
```


This service protects your system against newly discovered vulnerabilities, without the need to manually check for updates every day. It's particularly useful on workstations that are not closely monitored, such as personal computers, as it guarantees a baseline of security updates.


→ **Please note:** `unattended-upgrades` is limited to security packages from the `security` repository. It therefore does not apply standard software updates, which you'll have to do manually.


#### Manually update the entire system


Even if critical patches are installed automatically, it's important to regularly run a full manual update to benefit from the latest versions of software and components not covered by `unattended-upgrades`. To do this, run the command:


```bash
sudo apt update && sudo apt full-upgrade
```



- `apt update` synchronizes the list of available packages
- `apt full-upgrade` installs new versions, even if this means modifying certain dependencies (unlike `upgrade`, which is more conservative)


![Ubuntu terminal running sudo apt update && sudo apt full-upgrade: repositories refreshed, 3 packages upgradable, unneeded packages listed](assets/fr/084.webp)


After the update, you can clean unnecessary files with:


```bash
sudo apt autoremove --purge
```


This command removes obsolete packages and associated configuration files.


If you have installed software via Snap or Flatpak package managers, you can use these two commands to update them as well:


```bash
sudo snap refresh
flatpak update
```


#### Restart after certain updates


Some critical updates, such as those for the Linux kernel or libc (the standard C language library used by most programs), only take effect after a reboot of your machine. To find out whether a reboot is advisable, install the `needrestart` tool:


```bash
sudo apt install needrestart
```


Then run:


```bash
sudo needrestart
```


This program will analyze any services or processes still running older versions of libraries or kernels, and tell you whether a reboot is required to apply the updates.


![Ubuntu terminal running sudo needrestart after installing it: kernel and microcode up to date, no services or sessions need restarting](assets/fr/085.webp)


Keeping your system and software up to date is an essential reflex when it comes to computer security. Having an up-to-date Linux system is a guarantee of stability, security and performance.


### Firewall and network hardening


A firewall is a security tool that controls a computer's incoming and outgoing network connections. On Ubuntu, you'll use it to filter traffic to authorize only legitimate communications and block potentially malicious ones. This prevents unsolicited external intrusions, for example, to further protect your data and your system.


As soon as you install Ubuntu, securing your machine's network communications is an important step. Ubuntu includes a standard firewall: UFW (*Uncomplicated Firewall*). It allows you to manage incoming and outgoing connections with fine-grained control, without having to manually write complex rules.


#### Activate firewall


By default, UFW is installed, but inactive. To activate it:


```bash
sudo ufw enable
```


![Ubuntu terminal running sudo ufw enable, answered by Firewall is active and enabled on system startup](assets/fr/086.webp)


Once activated, you can check its status and current rules with:


```bash
sudo ufw status verbose
```


![Ubuntu terminal running sudo ufw status verbose: status active, default deny incoming, allow outgoing, disabled routed](assets/fr/087.webp)


By default, UFW adopts a strategy of rejecting unsolicited incoming connections while allowing outgoing traffic, which is a good security/functionality compromise for a general-purpose personal machine.


#### Authorize a service


If you need to make a service accessible remotely (such as an SSH server), you must explicitly authorize it:


```bash
sudo ufw allow 22/tcp comment 'SSH'
```



- `22` is the default port for the SSH service
- `tcp` is the protocol used
- The `comment` option lets you add a readable annotation to make it easier to interpret the rules later


You can check the rule with:


```bash
sudo ufw status numbered
```


![Ubuntu terminal adding the rule sudo ufw allow 22/tcp comment ‘SSH’, then sudo ufw status numbered listing 22/tcp ALLOW IN for IPv4 and IPv6](assets/fr/088.webp)


#### Define rules by IP range (local use)


It is possible to restrict access to certain services to a range of IP addresses, which can be useful in a local area network (LAN):


```bash
sudo ufw allow from 192.168.1.0/24 to any port 6881 proto tcp
```


This allows TCP connections on port 6881 only from the subnet `192.168.1.0/24` (typically your home Wi-Fi network).


#### Graphical interface: GUFW


If you're less comfortable with the terminal, there's a graphical interface called GUFW, which makes it easy to manage firewall rules with buttons, drop-down lists, and dialog boxes. To install:


```bash
sudo apt install gufw
```


Once installed, launch it via the applications menu. You'll be able to activate the firewall, authorize or block services and view filtered connections in real time.


![GUFW firewall window on Ubuntu: status on, incoming Deny, outgoing Allow, and three rules, SSH on 22/tcp and port 6881 for 192.168.1.0/24](assets/fr/089.webp)


→ **Good practices:** Even if you don't expose any network services to the outside world, a firewall is still useful for blocking certain types of scans or access. Also remember to disable unnecessary services and always keep your network software up to date. This hardening of the local network is a first line of defense in a broader security strategy, but we'll come back to this later in the course.


### Internet connection and network management


Under Ubuntu, network management is handled by *NetworkManager*, a service that centralizes wired connections, Wi-Fi, VPNs, modems, etc. It works in tandem with *netplan*, a low-level configuration tool that defines persistent network settings in YAML files. Together, these tools ensure both simplicity for everyday use and robustness for more complex cases (servers, manual configurations, etc.).


#### Management via graphical interface


For most users, the graphical interface integrated into GNOME (System settings → Network/Wi-Fi) is more than sufficient. It allows you to:


- Connect to an available Wi-Fi network
- Manage wired connections, proxies or VPNs
- View the current status of each network interface


This intuitive management mode covers most of the classic needs of a personal computer.


![Ubuntu Settings, Network page: wired connection (cable unplugged), VPN not set up and proxy off, managed from the graphical interface](assets/fr/090.webp)


#### Using the terminal with nmcli


For troubleshooting or remote access, the `nmcli` command allows you to manipulate *NetworkManager* from the command line.



- To display detected network interfaces:


```bash
nmcli device status
```



- To scan nearby Wi-Fi networks


```bash
nmcli device wifi list
```



- To connect to a Wi-Fi network


```bash
nmcli device wifi connect "wifi_name" password "password"
```


### Installing essential applications


Once your basic system is up and running, the next step is to install the software you need. Ubuntu offers several installation methods (APT, Snap, Flatpak), which we have detailed above. Here, we use APT whenever possible to maintain native integration with the system.


#### Web browser


By default, Ubuntu includes the Snap version of Firefox. This format provides better isolation (which is good in terms of security), but results in slower launch times, higher resource consumption, and some system integration limitations (file management, themes...).


If you prefer the native `.deb` version, you can install it from the official Mozilla PPA:


```bash
sudo add-apt-repository ppa:mozillateam/ppa
sudo apt update
sudo apt install firefox
```


Then, to prevent the system from automatically reverting to the Snap version during updates:


```bash
sudo apt-mark hold firefox
```


This freezes the currently installed `.deb` version. It will continue to be updated, but will remain in this format.


![Firefox welcome screen on Ubuntu after installing the .deb version, with We love keeping you safe and the Save and continue button](assets/fr/091.webp)


We'll look at browsers in more detail in a later chapter, to help you choose the one best suited to your needs, and configure it optimally.


#### Email


Thunderbird is the leading open-source e-mail client, also developed by Mozilla. It supports IMAP/POP accounts, calendars, extensions and OpenPGP encryption.


```bash
sudo apt install thunderbird
```


https://planb.academy/tutorials/computer-security/communication/thunderbird-91d02325-0361-4641-b152-8975890284a8
#### Office suite


LibreOffice is the most complete free office suite. It offers alternatives to Word, Excel and PowerPoint, with excellent compatibility with Microsoft Office formats (.docx, .xlsx, .pptx).


```bash
sudo apt install libreoffice
```


If you would like a more focused installation:


```bash
sudo apt install libreoffice-writer libreoffice-calc libreoffice-impress
```


These three packages cover the essentials: word processing, spreadsheet and presentation.


![LibreOffice Start Center on Ubuntu after the install, offering to create a Writer document, Calc spreadsheet, Impress presentation and more](assets/fr/092.webp)


Other alternatives also exist, such as OnlyOffice (closer to interface Microsoft Office), WPS Office (proprietary, but very fluid), or Calligra Suite (KDE project). These options can be installed via Flatpak, Snap or downloaded from their respective sites.


#### Multimedia


VLC is a universal media player, capable of playing most audio/video formats without additional codecs:


```bash
sudo apt install vlc
```


Ubuntu does not provide certain proprietary codecs (MP3, H.264...) by default, for legal reasons. The following package adds these essential elements:


```bash
sudo apt install ubuntu-restricted-extras
```


#### Graphics and design


For photo retouching and vector drawing, two open source references are available:


```bash
sudo apt install gimp inkscape
```


GIMP is an advanced photo-editing software, comparable to Adobe Photoshop, and Inkscape is a vector graphics software, comparable to Adobe Illustrator.


For video editing, you can install Kdenlive, which is comprehensive, intuitive and suitable for beginners and advanced users alike:


```bash
sudo apt install kdenlive
```


For audio editing, there's Audacity


```bash
sudo apt install audacity
```


For screen recording, streaming or creating live video content, there's OBS Studio


```bash
sudo apt install obs-studio
```


#### Development tools


If you are a developer, you can install a basic C/C++ development environment, Git, and other utilities with this command:


```bash
sudo apt install build-essential git curl
```


To install VSCode


```bash
sudo snap install code --classic
```


In addition to these few basic tools, I also recommend that you install essential security tools adapted to your use case, in particular a password manager and a VPN:


https://planb.academy/tutorials/computer-security/authentication/keepass-f8073bb7-5b4a-4664-9246-228e307be246

https://planb.academy/tutorials/computer-security/authentication/bitwarden-0532f569-fb00-4fad-acba-2fcb1bf05de9

https://planb.academy/tutorials/computer-security/communication/ivpn-5a0cd5df-29f1-4382-a817-975a96646e68

https://planb.academy/tutorials/computer-security/communication/mullvad-968ec5f5-b3f0-4d23-a9e0-c07a3e85aaa8

Finally, to conclude this chapter, here are a few best practices to follow daily:



- Use the `sudo` command only when strictly necessary. This command temporarily elevates your rights to perform an action as administrator. A `sudo` error (e.g. a `rm -rf`) can affect the whole system. You should also avoid switching to root mode (`sudo -i`) for long sessions, unless exceptionally necessary;



- Although Ubuntu automatically applies certain security patches via the `unattended-upgrades` service, this does not cover all software. You should perform a full manual update regularly:


```bash
sudo apt update && sudo apt upgrade
```


With this chapter on the basics of Ubuntu, you now have a functional, consistent Linux environment suitable for everyday use. You know how to install software, configure your network, keep your system up to date, and intervene via the command-line terminal.


This technical autonomy is the essential foundation to confidently approach the rest of this course. In the next section, we'll take a closer look at your workstation's security mechanisms and implement the first concrete measures to strengthen its resilience.





# Securing your computer

<partId>7fda3e41-ff0e-4fa0-8bd5-350d9ad5bbec</partId>


## Authentication and partitioning

<chapterId>c8350e86-5581-4d51-8207-fd4ee48502a7</chapterId>


Your computer's security begins with two important concepts in cybersecurity: authentication and partitioning. These two approaches form the basis for effectively protecting your machine, preserving your privacy and ensuring your digital sovereignty. In this chapter, we'll explore in depth how to manage these aspects on your computer.


### Protect access to your computer


Protecting physical and software access to your computer is the basis of its security. An unsecured machine can easily become an entry point for an attacker or allow sensitive data to leak out, even without an Internet connection. Whether you're using Windows, macOS or Linux, there are several basic measures you need to put in place to limit the risk of unauthorized access.


#### Operating system password


The session password (the one you are prompted for at startup or when waking from sleep) is the first barrier against intrusion attempts. It prevents a third party from accessing your data or manipulating your system if your machine is stolen or left unattended.


This password must be strong:


- It must be long enough. At present (June 2025), I recommend a minimum of 20 characters;
- It must combine upper and lower case letters, numbers and special characters;
- It should be as random as possible, and not contain any links to elements of your direct or indirect environment, such as a name, date or place.


![Hive Systems table of brute-force time by password length and character set: long passwords mixing all character types take billions of years](assets/fr/201.webp "Source: Hive Systems")


A complex password is bound to be difficult to remember. I therefore recommend using a password manager like Bitwarden or KeePass.


https://planb.academy/tutorials/computer-security/authentication/bitwarden-0532f569-fb00-4fad-acba-2fcb1bf05de9

https://planb.academy/tutorials/computer-security/authentication/keepass-f8073bb7-5b4a-4664-9246-228e307be246

Finally, change this password regularly (every 3 to 6 months) especially if your machine is used in shared or mobile environments.


#### Securing BIOS/UEFI access


Your computer's security doesn't begin once the operating system has been launched, but right from the start. Before Windows, Linux or macOS even runs, a program integrated into the motherboard, called BIOS or UEFI, depending on the generation of your machine, takes control of the machine to initialize the hardware and launch the boot process.


BIOS (*Basic Input/Output System*) is the predecessor of UEFI (*Unified Extensible Firmware Interface*). Today, UEFI is the standard on all modern computers.


By default, access to these settings is unprotected. An attacker with physical access to your machine (in a shared space, in case of theft or even temporarily without your knowledge) could enter Interface UEFI and modify critical settings. He could, for example:


- Change boot order to force launch of an external system from a USB key
- Disable security mechanisms such as Secure Boot
- Installing malware in your computer's firmware...


To protect yourself against these offline attacks, it's important to lock access to the BIOS/UEFI with a password. This password is separate from your operating system password and prevents unauthorized access to BIOS/UEFI.


To activate it, it will depend on your motherboard model, but generally you need:


- Restart your computer
- Immediately after power-up, quickly press the BIOS/UEFI access key specific to your machine (`Del`, `F2`, `F10`, `Esc`...)
- In the interface that appears, find the security or administrator password options
- Set a long, unique and random password, then save it
- Save changes and restart computer


![Laptop showing a UEFI Password prompt at startup, with an Enter Password field and an Ok button: the firmware is locked by a password](assets/fr/203.webp)


**Warning:** if you lose this password, you will be blocked and will have to reset the motherboard. So be sure to keep this password in a password manager or in a secure physical location.


In addition, enable the "Secure Boot" feature if it is available and not yet active. This mechanism prevents unsigned or altered code from executing at boot time. It's designed to block bootkits and rootkits, types of malware that infect the computer boot, even before the OS starts up.


Securing the UEFI is an often overlooked but absolutely crucial measure to protect your machine against advanced attacks. It is one of the few bulwarks against physical intrusion or pre-system manipulation.


#### Securing physical access to the computer


Securing a workstation is not limited to software protections: if a malicious individual gains physical access to your machine, they can bypass many barriers or compromise the system without your knowledge. This is particularly true for laptops, which are easy to transport, but also for any device left in a shared space, open to the public or even simply accessible to other people.


One of the most common (but underestimated) risks is leaving a computer unattended, even for a few minutes, in public places such as libraries, conferences, open spaces and hotel lobbies. This is not just a risk of theft: in a matter of seconds, a malicious person can connect a malicious USB stick, install spyware, modify boot parameters to force an external boot, or capture credentials by injecting a hardware keylogger.


In the same vein, I advise against using external accessories or peripherals that you do not control. Avoid inserting USB sticks, external hard drives, chargers or dongles into your computer if the origin of these objects is not known (new or owned by a trusted person). Some seemingly innocuous accessories may contain circuits capable of executing malicious commands as soon as they are plugged in. Conversely, don't lend out your own accessories or leave them unattended in accessible places: they could be exchanged for compromised versions.


To limit the risk of physical theft, you can equip a desktop PC with a physical locking system. Most professional PCs feature a Kensington security port, enabling a steel cable to be attached to a fixed piece of furniture. Variants are also available for laptops. These devices do not, of course, offer absolute protection against theft, but they are sufficient to deter opportunistic attacks.


![Laptop with a combination cable lock plugged into its Kensington security slot, next to the HDMI and USB ports](assets/fr/202.webp)


In addition, always switch off your machine when you're away from it, especially in an unsecured environment. Unlike simple standby, a complete shutdown prevents the OS from loading, and protects against certain attacks targeting RAM. It also activates your BIOS/UEFI security.


Finally, one of the most important measures you can take to protect yourself from theft is to activate full disk encryption. This protects your data by making it inaccessible without a password, even if the disk is extracted and plugged into another machine. On some systems, this encryption is enabled by default:


- macOS uses FileVault
- Windows uses BitLocker, but its activation depends on the machine and OS version
- Linux distributions do not automatically encrypt the disk, unless this option is selected during installation. You can use LUKS to encrypt the disk

https://planb.academy/tutorials/computer-security/data/luks-13d9928b-08b1-478c-a1b4-67617978584a

In all cases, the decryption password must be strong, distinct from the system password, and stored in a secure password manager. If you're using an external disk or USB key containing sensitive data, also consider encrypting them individually with tools like VeraCrypt.


https://planb.academy/tutorials/computer-security/data/veracrypt-d5ed4c83-7c1c-4181-95ea-963fdf2d83c5

### The principle of least privilege


The principle of least privilege is a fundamental rule in cybersecurity, according to which each entity (a human user, a software program, a system process, etc.) should only have the rights strictly necessary to accomplish its tasks. In other words, never grant more authorizations than necessary, as each additional permission increases the system's attack surface.


In concrete terms, on your personal computer, this means that your main user account must not have administrator rights for everyday activities: web browsing, checking email, office work, etc. Indeed, if malicious software is executed by an account with elevated rights, it will be able to modify system files, install persistent services, or disable security protections. Conversely, if it is run in a restricted environment, its ability to cause harm will be limited.


On Windows, most users have an administrator account by default, even though this is bad practice. I recommend that you create a standard user account for everyday use, and leave the administrator account for operations that really need it. When you try to perform a task that requires elevated privileges, Windows will simply ask you to enter the administrator's password rather than simply clicking on the "*YES*" button.


![Windows User Account Control prompt from a standard account: to let an unknown-publisher app make changes, enter an admin username and password](assets/fr/204.webp)


Under Linux, this principle of least privilege is better applied. By default, you have a user account with limited rights, and you can raise your privileges temporarily with the `sudo` command. It is also possible to configure `sudo` to authorize only certain commands depending on the user (via `/etc/sudoers`).


![Ubuntu terminal running sudo apt update && sudo apt full-upgrade, waiting for the sudo password before acting with administrator rights](assets/fr/064.webp)


On macOS, although the first account created often has administrative rights, the system uses a mechanism similar to `sudo`: you need to confirm your actions with a password for any critical operation. Nevertheless, it's perfectly possible to create a standard user account and reserve the administrator account for occasional use, which I recommend if the computer is used by several people.


This compartmentalization is not limited to human users. Many applications require elevated privileges on installation, and then continue to run with these rights when they are no longer needed. I therefore advise you, wherever possible, to prefer applications that run in user mode, to uninstall software you no longer use, and to be vigilant about elevation-of-privilege requests.


### Multisession: separate environments


In addition to separating administrator accounts from standard accounts, a complementary best practice is to create several distinct user sessions on the same computer to partition usage according to its nature. This approach is based on a simple logic: by compartmentalizing your activities into separate environments, you reduce the attack surface of each environment and limit the consequences of any security incident.


All modern operating systems allow multiple user accounts to be created on a single machine. These accounts each have their own personal space: files, applications, settings and network sessions are not shared between them, unless explicitly authorized.


For example, you could structure your sessions as follows:


- An account dedicated to your professional activity, where you install only the software you strictly need (office suites, collaboration tools, professional messaging...). This session must not be used for free web browsing or software testing;
- An account for personal use, used for everyday web browsing, social networking, streaming, or installing consumer applications. This is typically the session most exposed to browser attacks or suspicious downloads;
- An account reserved for sensitive activities, such as consulting bank accounts, managing your Bitcoin [wallets](https://planb.academy/resources/glossary/wallet), or any other use requiring a high level of security. This account should be used exclusively for these tasks, with software installed limited to what is strictly necessary, and with a stricter network configuration;
- A guest or highly restricted account, intended exclusively for occasional use by family members, for example. This account must obviously have no administrator rights and limited access.


There are several advantages to adopting this approach. Firstly, applications installed in a session cannot interfere with those of others (except in the case of privilege elevation). Secondly, if a session is compromised, for example via downloaded malware, the impact is generally contained within the limits of that account. This means that your business documents or Bitcoin wallets will remain inaccessible to malware if they are kept in another, properly isolated session.


On Linux, this separation can be reinforced by mechanisms such as AppArmor or SELinux, which can be used to further restrict access rights for each session.


![Logos of AppArmor (red A on a shield) and SELinux (Tux the penguin with a vault door), two Linux tools to restrict access rights](assets/fr/205.webp)


It's important to note that multisession does not replace the use of a non-administrator account, nor the application of the principle of least privilege. It complements it by adding a layer of logical isolation, which is easy to set up and particularly effective for hybrid family or professional use.


Finally, another approach, more radical but particularly effective, is to dedicate a separate computer to each use, for example: one laptop dedicated exclusively to professional activity, another for personal use, and a third simple, well-secured one reserved for sensitive activities.


### Virtual machines


Virtual machines (or "VMs") enable you to create completely isolated environments within your computer. A VM simulates an independent computer with its own operating system, applications and settings, but functions in reality as a program running on your main machine.


This technology is based on a hypervisor, a software program that manages the creation and execution of VMs. The best-known solution is VirtualBox, an open-source, cross-platform software package. It makes it easy to create a VM in just a few clicks, by allocating specific resources to it.


![Oracle VM VirtualBox Manager listing several virtual machines, Ubuntu, Windows Server, Oracle Linux and CentOS, each running or powered off](assets/fr/206.webp)

https://planb.academy/tutorials/computer-security/operating-system/virtualbox-6472f5be-10ce-4a07-8b24-097bfbcedd65

In terms of IT security, one of the great advantages of virtual machines is their ability to compartmentalize. A VM does not share its files, processes or network access with the host system, unless you explicitly configure these exchanges. So if a VM is infected by malware, or if you test sensitive software inside it, the impact remains confined to that virtual machine: your main system remains intact, provided the isolation parameters are respected (no shared directories, no USB devices passed to the VM...).


A VM can enable you to test suspicious software: if you download a program from an unreliable source or a dubious site, you can first run it in a VM to observe its behavior in complete safety. This can also be useful when browsing risky sites: you can dedicate a VM to the consultation of sensitive or unknown web content, which reduces the chances of malicious script attacks or exploitation of browser vulnerabilities. In short: using a VM allows you to easily isolate a specific use from the rest of your system.


Finally, it's important to understand that the security provided by VMs depends on their correct configuration. By default, some hypervisors authorize file exchanges between the host and the VM, or allow access to USB peripherals. These functions should be disabled to maximize isolation.


### Sandboxing


Sandboxing is a computer security method that involves running an application or process in an isolated, highly restricted environment. The aim is to strictly limit the application's interaction with the rest of the system. Should a threat arise, its effects are normally contained within this perimeter.


Unlike virtual machines, which simulate a complete operating system with its own resources, sandboxing is lighter, quicker to deploy and less resource-intensive. It relies on mechanisms for limiting access rights: to memory, files, network, peripherals... A sandboxed application can, for example, read a temporary file but never access your personal directory or file system.


Here are some concrete solutions for sandboxing, depending on your OS:


**Windows**


- Windows Sandbox (only available in Windows 10/11 Pro and Enterprise);
- Sandboxie Plus (open source).


**Linux**


- Firejail: a powerful, lightweight tool that isolates applications using predefined profiles. It works well with a wide range of applications, including Firefox, VLC and Telegram;
- Flatpak: as we have already seen, this is not sanboxing software per se, but a software package manager that integrates sandboxing: each application installed via Flatpak is isolated from the host system by default, with fine-grained control of permissions (access to microphone, camera, network, etc.).


**macOS**


- On macOS, sandboxing is a native feature built into the kernel, but is only activated if specified by the software developer. App Store applications are automatically sandboxed, but those installed from the web (or from the command line) are not sandboxed by default.


Finally, while sandboxing offers an effective layer of protection, it's important to understand that it's not a complete replacement for a VM or a well partitioned system.


Now that we've covered the security of your computer through authentication and compartmentalization, in the next chapter we'll look at good maintenance practices to further enhance its security.


## Reducing faults through maintenance

<chapterId>71d7fd95-ce1d-43d8-9a66-be7b425857fc</chapterId>


Many people think that installing antivirus software or choosing the right password is enough to protect their computer. But there's much more to computer security than a simple one-off configuration. The reality is far more complex: the majority of cyber-attacks take advantage of vulnerabilities in outdated systems and software. In other words, computer security also involves regular maintenance of your machine.


In this chapter, I'll take you step-by-step through how to effectively maintain your computer, and minimize the risk of compromise.


### Operating system update


As we saw at the start of this course, the operating system manages hardware (processor, memory, disks, peripherals, etc.), executes programs, organizes files and manages network connections. It is therefore a critical component on your machine.


#### Why update your OS?


Because of its complexity, no OS version is totally free of vulnerabilities. We're talking here about tens of millions of lines of code. These security flaws can be exploited by attackers to execute malicious code, gain unauthorized privileges or compromise the entire system. Some of these vulnerabilities are discovered responsibly by cybersecurity researchers, while others are already being actively exploited without the general public being aware of them: these are known as zero-day vulnerabilities.


Operating system vendors regularly release security updates designed to correct these vulnerabilities. Failure to install these patches is tantamount to deliberately leaving the door open to attacks, even if you think your usage is modest or your data worthless.


It's not just a question of fixing visible bugs, but of acting on your system's attack vectors. The fewer vectors there are, the fewer levers attackers have to compromise your machine.


Specifically, I recommend that you enable automatic updates. This feature is natively available on all modern systems. Windows Update, for example, handles this by default on Windows 10 and 11 machines. On macOS, security updates are integrated into the system update system. On Linux, depending on the distribution used, tools such as `unattended-upgrades` (Debian/Ubuntu) or `dnf-automatic` (Fedora) allow you to schedule updates.


Finally, bear in mind that in many cases, certain critical updates only take effect after a reboot. So it's important to reboot your machine regularly, especially after a system update. Updating your operating system often only takes a few minutes, but is one of the most effective bulwarks against many attacks.


#### How do I update my OS?


Even if automatic updates are enabled on your system, it's still important to check manually, at regular intervals, that there are no pending updates. Let's take a look at how to do this, depending on your system:



- *Windows* operating system


Windows features a centralized update manager called "Windows Update". This automatically downloads and installs updates, security patches, device drivers, and sometimes even microcode for the processor.


To manually check the status of updates :


```txt
Settings → Windows Update → Check for updates
```


Don't forget to check for optional updates in the same menu.



- *Linux* operating system


Linux distributions are based on a system of packages maintained by the community and your distribution's maintainers. Updates are applied via the package manager.


Under Debian (i.e. Ubuntu) :


```bash
sudo apt update && sudo apt upgrade -y
```


![Ubuntu terminal running sudo apt update && sudo apt upgrade -y: repositories refreshed and 75 packages can be upgraded](assets/fr/213.webp)


If you prefer to use a graphical Interface, on Ubuntu there's the *Software Updater* tool that lets you manage updates easily without going through the terminal.


![Ubuntu Software Updater window checking for updates, with a progress bar and a Stop button](assets/fr/214.webp)


Under Red Hat (Fedora) :


```bash
sudo dnf upgrade
```


Under Arch Linux :


```bash
sudo pacman -Syu
```




- *MacOS* operating system


Apple centralizes its system updates in the Interface settings. To check availability:


```txt
Apple menu → System Settings → General → Software Update
```


macOS automatically downloads security, system and application updates via the "*Automatic Updates*" option in the same menu.


![macOS System Settings, General, Software Update: macOS Sequoia 15.5 available with Update Now and Update Tonight, automatic updates on](assets/fr/212.webp)


### Software updates


Your computer's security doesn't just depend on your operating system. Every piece of software you install represents a potential entry point for attacks. As soon as a program has an uncorrected security flaw, it can be exploited to compromise your system or steal your data.


Some software is more sensitive than others, because it interacts directly with the outside world or manipulates potentially hostile files. Among the most critical software are :



- *Web browsers*: they are at the front line of attacks, as they process unverified content in real time and have a particularly large attack surface. What's more, they play a central role in protecting your personal data. And, above all, they tend to replace many software applications formerly used locally (e-mail clients, office suites, media players...). But we'll come back to this point in the next section of the SCU202 course;



- *Mail clients*: they receive attachments or links from external sources that are uncontrollable and therefore risky;



- *Communication tools* (TeamViewer, Zoom, Signal, Teams...): due to their interactive nature, they are targets for espionage attacks or remote control attempts. In the same way as e-mail clients, communication tools can be used as vectors for phishing attempts or the distribution of malicious attachments;



- *Antivirus, firewall and other detection solutions*: these tools generally enjoy elevated privileges, as they continuously scan your files, processes and network connections. An outdated signature base, poor configuration or a vulnerability in the software itself can allow malware to go undetected, or even to gain elevated privileges.


Of course, these risks do not arise solely from poor maintenance, but it is important to pay particular attention to updating these sensitive software programs. I'm simplifying here, but of course, all your other software also needs to be regularly updated. Let's take a look at how to do just that, depending on your operating system.


#### Under Windows


On Windows 11, the *Winget* utility is integrated into the system. It allows you to list and update most of the software installed on your computer, directly via the terminal. Simply run Windows PowerShell:


```CMD
winget upgrade --all
```


This command queries public repositories for the latest versions of the software you have, and updates them automatically.


![Windows PowerShell running winget upgrade, which lists 14 upgradable programs, then winget upgrade oh-my-posh downloading and installing it](assets/fr/211.webp)


Unfortunately, this command doesn't work for all software. That's why I recommend that you keep a list of all your software and manually check for updates on a regular basis, especially for sensitive applications. For the most critical software, such as your antivirus or web browser, I advise you to carry out this check on a daily basis.


#### Under Linux (Debian/Ubuntu)


The strength of Linux distributions lies in their centralized software management. The package manager (`APT` in Debian's case) keeps the system and all installed software up to date via the official repositories.


In the same way as for the OS update, to perform a global update of your software, simply run:


```bash
sudo apt update && sudo apt upgrade
```


This basic command refreshes the list of available packages (`apt update`) and then applies the necessary updates (`apt upgrade`).


For a more complete update, you can also use this command:


```bash
sudo apt update \
&& sudo apt full-upgrade -y \
&& sudo apt autoremove -y \
&& sudo apt autoclean
```



- `sudo apt full-upgrade` updates all installed packages, including those that require dependencies to be added or removed. `-y` allows you to automatically answer "yes" to any confirmation the package manager may ask you for;
- `sudo apt autoremove -y`: removes unnecessary dependencies ;
- sudo apt autoclean`: cleans the cache of obsolete packages.


![Ubuntu terminal running sudo apt update && sudo apt full-upgrade -y && sudo apt autoremove -y && sudo apt autoclean, split over four lines](assets/fr/215.webp)


If you have software distributed as Flatpak or Snap packages, some update automatically, but you can update them all manually with the command:


```bash
flatpak update sudo snap refresh
```


#### Under macOS


Software installed via the App Store can be easily updated in the following menu:


```txt
Apple menu → App Store → Update All
```


You can also activate automatic application updates in the App Store settings.


However, not all the applications installed on your Mac come from the App Store. For other applications, you'll have to update them manually. So, as with Windows users, I recommend that you keep a list of all your software and check regularly for new versions, especially sensitive ones like your web browser.


### Uninstalling software


From an IT security perspective, the less software you have installed, the fewer potential entry points you have for an attacker. Every application installed on your system may contain security holes, even if you never use it. This is known as the attack surface: the larger it is, the greater the risk. Reducing this surface by removing unnecessary software is a simple but effective preventive measure.


Some pre-installed applications or programs installed for one-off use may remain on your computer for months without being used, while continuing to receive updates or interact with your system. Worse still, if these programs are no longer maintained, they may contain vulnerabilities.


#### Under Windows


To access the list of installed applications:


```txt
Settings → Apps → Installed apps
```


Go through this list of software and remove anything you no longer use, or don't know what it's for (after a quick internet check if necessary). Be careful with system software, but don't hesitate to uninstall pre-installed games, dubious maintenance tools or marketing applications.


#### Under Linux (Debian/Ubuntu)


Open a terminal and run the following command to delete a software program:


```bash
sudo apt remove name_of_the_software
```


![Ubuntu terminal running sudo apt remove gimp: GIMP removed, with a hint to run sudo apt autoremove for the leftover dependencies](assets/fr/216.webp)


Then run this command to automatically remove any dependencies that are no longer needed:


```bash
sudo apt autoremove
```


#### Under macOS


Under macOS, there are 2 main methods: via *Launchpad* or via *Finder*. If the application has been downloaded from the App Store, open *Launchpad* (from the Dock or the `/Applications` directory), locate the application, then hold down the Option key or perform a long click until the icons start to shake. Then click on the cross next to the application, and confirm deletion.


![macOS Launchpad with the app icons shaking and showing delete crosses, and a prompt asking whether to delete the application Keynote](assets/fr/210.webp)


If the delete button doesn't appear, the application hasn't been installed from the App Store. In this case, use *Finder*. Close the application first, if it's running. Open *Finder*, go to the `/Applications` directory, select the application you wish to delete, then move it to the recycle garbage can. Finally, empty the recycle garbage can to complete the uninstall.


#### Don't forget browser extensions


Your browser's extensions and add-ons are often overlooked, but they too represent a frequent attack vector. A malicious or outdated extension can intercept your browsing data, inject code or discreetly spy on you.


Go to your browser settings and disable or delete any extensions you don't use or know about. Keep only those that are strictly necessary, from trusted sources and still maintained.


### System monitoring and auditing


Cybersecurity also involves monitoring system activity. This proactive approach makes it possible to spot abnormal behavior (suspicious connections, unusual processes, unauthorized access attempts, etc.) early on and intervene before a serious incident occurs.


If you set up an auditing routine (even a basic one) you can detect the presence of malware, sleeping Trojans or spyware at an early stage. Such monitoring can be carried out using specialized tools.


#### Under Windows


As we saw in the previous section, Windows has historically been more exposed to computer attacks, due to its wide adoption and technical specificities. It is therefore important to complement basic protection with advanced diagnostic tools:



- *Microsoft Defender*: on Windows, having a good antivirus is a basic necessity. For many years, Microsoft Defender (formerly Windows Defender), the system's built-in antivirus, was considered unreliable, and third-party solutions were recommended instead. But this software has improved considerably over time, and is now, in my opinion, sufficient to provide basic protection for personal use. That said, we mustn't overestimate the role of antivirus software: it's above all your own digital practices that ensure your security. One of Defender's advantages is its native integration with Windows. In addition to real-time protection, it offers comprehensive scans that you can schedule weekly or run manually at regular intervals.


![Windows Defender logo, a blue shield split into four panes: the antivirus built into Windows](assets/fr/007.webp)



- *Sysinternals Suite*: this is a much more advanced set of tools offered by Microsoft for diagnosing, monitoring and troubleshooting Windows. Here are the main tools in this suite:
- **Process Monitor**: allows you to observe active processes, file accesses, registers, etc. in real time;
- **Autoruns**: displays all programs launched at startup, helping you to quickly detect persistent malware or applications that shouldn't be running;
- **Process Explorer**: monitors processes and detects suspicious behavior;
- **TCPView**: visualizes active network connections (detection of abnormal connections);
- **Sigcheck**: checks digital signatures on files for malicious code.


![Sysinternals Suite on Windows: Process Explorer listing running processes, beside PowerShell showing the suite’s tools and the handle help](assets/fr/207.webp)



- *GlassWire*: a network monitoring tool. It tracks incoming and outgoing connections in real time, and alerts you to unusual activity.


![GlassWire network monitor on Windows: firewall on, active apps such as Chrome, Telegram and Edge with their incoming and outgoing traffic](assets/fr/208.webp)


#### Under Linux


On a well-maintained Linux machine used for personal purposes, the risks are lower. Nevertheless, here are some advanced tools for monitoring your system :



- *Fail2ban*: monitors system logs for unsuccessful access attempts (such as brute-force SSH login attempts). When suspicious behavior is detected, it temporarily bans the offending IP address via `iptables` ;


![Ubuntu terminal enabling and starting fail2ban with systemctl, then sudo fail2ban-client status showing one jail, sshd](assets/fr/217.webp)



- *Lynis*: a comprehensive security audit tool that analyzes your system for misconfigurations, known weaknesses or deviations from best practice. It generates an easy-to-read report, with a security score and recommendations.


![Ubuntu terminal at the end of a Lynis security scan: hardening index 66, 250 tests performed, firewall found, no malware scanner](assets/fr/218.webp)

https://planb.academy/tutorials/computer-security/operating-system/lynis-1cf865b3-a352-4dd2-94d2-f17fa65547af

#### Under macOS


macOS is renowned for its security, thanks in particular to its application signature policies and relatively closed architecture. For personal use, an up-to-date machine with default settings already offers decent security. To take your system monitoring a step further, I recommend :



- *KnockKnock*: scans all elements configured to run at startup (agents, daemons, kernel modules...) and identifies those that are potentially suspicious, unsigned or unknown. It allows you to quickly identify malicious persistence on your system.


![KnockKnock on macOS after a scan: Login Items category selected, each startup item listed with its path and a VirusTotal score of 0](assets/fr/209.webp)


### Conclusion: safety is a matter of regularity


Optimal computer security is not achieved by installing specific tools once, but by regular, rigorous and methodical maintenance. Keeping your operating system up to date, upgrading critical software, deleting unnecessary software and actively monitoring the system are the cornerstones of good maintenance. More generally, these best practices apply to all your digital tools: connected objects, servers, smartphones...


In the next chapter, we'll look at how you can avoid installing malware in practice, by learning how to check the integrity and authenticity of the files you download to your computer.



## Software integrity and authenticity

<chapterId>ffa06aeb-0b90-4271-a385-9a752c1bb5ed</chapterId>


Installing software on your computer may seem like a trivial operation, but in reality it represents a very serious potential risk to your computer security. In fact, downloaded software can be altered or infected by attackers, who take advantage of this opportunity to inject viruses, Trojans and other types of malware into your system.


Checking the integrity and authenticity of software before installation is therefore a very important security practice, especially when it comes to sensitive software such as Bitcoin wallets or password managers. This practice ensures that downloaded software corresponds exactly to that published by the original developer, without alteration.


In this chapter, we'll take a look at how to check the integrity and authenticity of a file, and how to carry it out on your operating system.


### Why verify software integrity and authenticity?


When you download software from the Internet, you implicitly trust the file to run on your machine. But this trust should never be blind. So it's important to understand two fundamental concepts: file integrity and authenticity.


#### Integrity: ensuring that no alteration has occurred


The integrity of a file guarantees that it has not been modified, intentionally or unintentionally, between the time it was published by the developer and the time you downloaded it. Even the slightest modification can be enough to insert malicious code into software.


These modifications are not visible to the naked eye: the downloaded file may open and run perfectly normally, while at the same time executing malicious behavior. Hence the importance of verifying its integrity using cryptographic fingerprints (Hash).


#### Authenticity: guaranteeing that the software comes from the right source


A file may be intact (unmodified), but have been published by a malicious entity usurping the identity of the legitimate developer. Authenticity therefore aims to confirm that the file really does come from the official source, and not from an impostor, an unverified mirror site, or a hacker who has compromised the distribution server.


This verification of origin is made possible by the [digital signature](https://planb.academy/resources/glossary/digital-signature), a cryptographic mechanism that links the file to the developer's [private key](https://planb.academy/resources/glossary/private-key). When you verify this signature using the developer's [public key](https://planb.academy/resources/glossary/public-key) (distributed via secure channels), you can be sure that the file actually comes from that person.


By checking both authenticity (i.e. that the installation file comes from the right source) and integrity (i.e. that it has not been modified since it was published by the legitimate developer), you can be sure you're installing the right software.


#### Technical solutions: Hash and digital signature


To do this, we're going to use 2 cryptographic tools. The first is hashing. A Hash is a short character string calculated deterministically and unpredictably from the contents of a file, using a hash algorithm such as SHA-256. Two strictly identical files will have exactly the same Hash, but the slightest modification to the file will cause the Hash to change completely.


The legitimate developer usually publishes the Hash of the original file on its official website. For your part, you will locally calculate the Hash of the installation file you downloaded, in order to compare the two. If the two fingerprints match, you can be sure that the downloaded file is genuine and has not been tampered with.


The second tool is the digital signature. This verifies the authenticity of the installation software. The developer signs the file containing Hash with his private key, and you can verify this signature using the corresponding public key. This proves that the file has been published by the right person.


This system relies on asymmetric [cryptography](https://planb.academy/resources/glossary/cryptography) and tools such as GnuPG (command line) or Kleopatra (Interface graphical for Windows). These tools must be properly configured, and the developer's public key must be verified via a secure channel (official website, fingerprint on Twitter...). Let's take a look at the practicalities.


To learn more about cryptographic [hash functions](https://planb.academy/resources/glossary/hash-function) and digital signatures, I invite you to take the free CYP 201 course offered on Plan ₿ Academy:


https://planb.academy/courses/46b0ced2-9028-4a61-8fbc-3b005ee8d70f

### Verify software integrity and authenticity


#### Prerequisites


If you're running Linux, GPG is preinstalled on most distributions. If not, you can install it with the following command:


```bash
sudo apt install gnupg
```


![Ubuntu terminal after sudo apt install gnupg: GnuPG is already installed in its newest version, nothing to do](assets/fr/232.webp)


For macOS, if you haven't already installed the Homebrew package manager, do so with the following commands:


```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile

eval "$(/opt/homebrew/bin/brew shellenv)"
```


Then install GPG with this command:


```bash
brew install gnupg
```


For Windows, if you don't have GPG, you can install [Gpg4win](https://www.gpg4win.org/).


![Gpg4win home page with the green Download Gpg4win 4.3.1 button, to get GPG on Windows](assets/fr/219.webp)


#### Download documents


To get started, you'll need several documents relating to the software you wish to install. In this example, we'll be checking out *Sparrow wallet*, a Bitcoin wallet manager. The process will be similar for any other software: all you need to do is find the right files for verification.


Visit the official website of [Sparrow wallet in the "_Download_" section](https://sparrowwallet.com/download/). If you'd like to check out another program, please visit the site for that program.


![Sparrow Wallet Download page, latest release 2.0.0, with the Sparrow Desktop installers for macOS, Windows and Linux](assets/fr/220.webp)


You can also go [to the project's GitHub repository](https://github.com/sparrowwallet/Sparrow/releases).


![GitHub Releases page of the sparrowwallet/sparrow repository showing version 2.0.0, tagged Latest, and its changelog](assets/fr/221.webp)


Download the software installer for your operating system.


![Sparrow Wallet download table, an arrow pointing at the installer links for each operating system](assets/fr/222.webp)


You'll also need the Hash of the file, often called "_SHA256SUMS_" or "_MANIFEST_".


![Sparrow Wallet download table, an arrow pointing at the Manifest row, sparrow-2.0.0-manifest.txt, the file of hashes](assets/fr/223.webp)


Also download the PGP signature of the file. This is the `.asc` document.


![Sparrow Wallet download table, an arrow pointing at the Manifest Signature row, the sparrow-2.0.0-manifest.txt.asc file](assets/fr/224.webp)


Be sure to place all these files in the same directory to facilitate the following steps.


Finally, you'll need the developer's public key to verify the PGP signature. This key is generally available on the software's official website, on the project's GitHub repository, sometimes on the developer's social networks, or on specialized platforms such as Keybase.


In the case of *Sparrow wallet*, you can find the developer's public key [Craig Raw on Keybase](https://keybase.io/craigraw). To download it directly from the terminal, run the following command:


```bash
curl https://keybase.io/craigraw/pgp_keys.asc | gpg --import
```


![Windows Command Prompt running curl https://keybase.io/craigraw/pgp_keys.asc | gpg --import: Craig Raw’s public key imported](assets/fr/225.webp)


![Ubuntu terminal running curl https://keybase.io/craigraw/pgp_keys.asc | gpg --import: Craig Raw’s public key imported](assets/fr/233.webp)


To make sure that you're using the developer's real public key, and not one usurped by an attacker, I recommend that you cross-check sources: check that the key fingerprint matches on Keybase, on the project's official website, and on any social networks or communication channels of the developer.


#### Signature verification


The signature verification process is identical on Windows, macOS and Linux. You should have already imported the public key in the previous step, but if you haven't yet done so, you can import it using the following command:


```bash
gpg --import [key_path]
```


Replace `[key_path]` with the location of the developer's public key file.


![Windows Command Prompt importing the downloaded pgp_keys.asc with gpg --import: Craig Raw’s key is already there, unchanged](assets/fr/226.webp)


Check the signature with the following command:


```bash
gpg --verify [file.asc]
```


Replace `[file.asc]` by the path of the signature file. In the case of Sparrow, this file is called "_sparrow-2.0.0-manifest.txt.asc_" for version 2.0.0.


![Windows Command Prompt with the command gpg --verify followed by the path of sparrow-2.0.0-manifest.txt.asc highlighted](assets/fr/227.webp)


![Ubuntu terminal: cd Downloads, then gpg --verify on the Sparrow manifest .asc signature file](assets/fr/234.webp)


If the signature is valid, GPG will explicitly confirm it. You can then proceed to the next step, since this verification attests to the authenticity of the file.


![Windows Command Prompt, gpg --verify result with “Good signature from Craig Raw” highlighted, above the untrusted-key warning](assets/fr/228.webp)


![Ubuntu terminal running gpg --verify on the Sparrow 2.2.3 manifest, with the highlighted line reporting a good signature from Craig Raw](assets/fr/235.webp)


#### Checking the Hash


Now that the authenticity of the file containing the hashes has been confirmed, it's time to check the integrity of the installer file, based on this authenticated file. The aim is to compare the Hash of your installer with the one indicated in the `.asc` file. If the two match, this guarantees that the software code has not been altered in any way.


On Windows, open a terminal and run the following command:


```bash
CertUtil -hashfile [file_path] SHA256 | findstr /v "hash"
```


Replace `[file_path]` with the installer location.


![Windows Command Prompt with the CertUtil -hashfile command on Sparrow-2.0.0.msi with SHA256 highlighted](assets/fr/229.webp)


The terminal returns the Hash of the downloaded software.


![Windows Command Prompt showing the SHA256 hash of Sparrow-2.0.0.msi returned by CertUtil, highlighted](assets/fr/230.webp)


Then compare the result with the corresponding value in the "_sparrow-2.0.0-manifest.txt_" file.


![The CertUtil hash of Sparrow-2.0.0.msi next to the same hash in sparrow-2.0.0-manifest.txt, both highlighted: they match](assets/fr/231.webp)


In my case, the two hatchings match perfectly.


Under macOS and Linux, the hash verification process is automated, so there's no need to manually compare the two fingerprints, as may be the case under Windows.


Simply run this command under macOS:


```bash
shasum --check [file_name] --ignore-missing
```


Replace `[file_name]` with the name of the authenticated file containing the hashes. For example, for Sparrow wallet version 2.0.0:


```bash
shasum --check sparrow-2.0.0-manifest.txt --ignore-missing
```


If the hashes match, the output should be:


```bash
Sparrow-2.0.0.dmg: OK
```


Under Linux, the command is similar:


```bash
sha256sum --check [file_name] --ignore-missing
```


And if the hashes match, you should get:


```bash
sparrow_2.0.0-1_amd64.deb: OK
```


![Ubuntu terminal running sha256sum --check on the Sparrow manifest with --ignore-missing: the .deb installer is OK](assets/fr/236.webp)


You can now rest assured that the software you've downloaded is both genuine and honest. You can now install it on your machine.


![Ubuntu terminal: after the OK hash check, sudo apt install installs the verified Sparrow Wallet .deb package](assets/fr/237.webp)


Verifying integrity and authenticity is a fairly straightforward practice, but it provides concrete, effective protection against the vast majority of threats associated with downloading and installing software.


In the next chapter, we'll take a closer look at data management. We'll look at how you can protect yourself against two major risks: data loss and data theft.



## Encryption and data protection

<chapterId>bcba9b26-72d2-446b-b23c-89927a2e857c</chapterId>


Protecting your personal data is an important part of ensuring your digital sovereignty, privacy and security. The risks to your data are manifold: hacking, loss of hardware or even physical seizure. By implementing effective backup and encryption strategies, you can avoid most of these potential threats.


In this chapter, we'll look in detail at how to back up and encrypt your data, as well as clean up sensitive information on your documents.


### Backing up your data


#### Why back up your data?


Regular backup of your personal or business data is an absolutely essential security measure, often neglected until it's too late. Contrary to popular belief, backing up data is not an optional or company-only task: it concerns every computer user. Whether you have work documents, family photos, personal documents or any other sensitive content, this data can suddenly disappear for any number of reasons:



- Hardware failure: HDDs and SSDs have a limited lifespan. Without warning, they can fail, rendering data inaccessible.



- Computer attack: some malware, particularly ransomware, encrypts your files locally and demands a ransom in exchange for the decryption key. Without an independent backup, you're at their mercy.



- Human error: mishandling, accidental deletion or unintentional formatting can lead to irreversible loss.



- Physical disaster: fire, water damage, theft or even a power surge can render your equipment unusable in an instant.


That's why you need a rigorous, planned and resilient backup strategy.


#### The 3-2-1 method: a robust safety standard


The "3-2-1" rule is a recognized standard in IT security. It's based on simple but highly effective principles that guarantee fault and incident tolerance. Here's how it works:



- 3 copies of your data: this includes the original (the files on your computer) and two additional backup copies.



- 2 different storage media: the aim is to avoid a hardware problem affecting all your media at once. For example, an external hard drive + a cloud; or a NAS + your computer.



- 1 off-site copy: this copy must be located away from your main premises (at a relative's home, on a remote server, in a secure cloud...). It protects you against local incidents such as fire or burglary.


Let's take the example of a standard user, Alice, who wants to secure her personal data.


Alice keeps a version of her files on her laptop, where she uses them daily. In order to have at least two separate media, she regularly (every Monday, for example) copies all her data onto a USB stick, which she keeps at home. To protect herself against the theft of her files in the event of physical loss or theft, Alice encrypts this USB stick using suitable software (we'll see how to do this later in this chapter).


With this configuration, Alice is already protected against many common threats. However, one risk remains: in the event of a fire or burglary at her home, her two local copies (the computer and the USB stick) could disappear at the same time. To mitigate this risk, she decides to use a cloud storage service, to which she also synchronizes her files on a regular basis.


https://planb.academy/tutorials/computer-security/data/proton-drive-03cbe49f-6ddc-491f-8786-bc20d98ebb16

Alice thus respects the 3-2-1 rule: it has 3 copies of its files (computer, USB key, cloud), stored on at least 2 different media (internal disk, USB key, remote server), with at least 1 off-site copy (the cloud server).


This strategy guarantees excellent resilience: if her computer crashes, she can restore her files from the USB stick or the cloud; if the cloud storage provider suffers a major breakdown, she still has her files locally; and even in the event of a burglary where her laptop and USB stick are stolen, she can recover her data via the cloud service.


![Orange drawing of a laptop sending folders to an SSD and to a server rack: copies of your files on separate media](assets/fr/255.webp)


#### Automate to avoid forgetting


One of the best ways of ensuring good backup hygiene is automation. Configure your tools so that backups run automatically according to a schedule (every night, every week...). This prevents oversights and guarantees continuity even in the event of temporary unavailability on your part.


In practical terms, there are several ways to automate your backups. You can, for example, create a Python script that runs automatically to copy your data to an external medium. It's a simple, customizable solution.


If you have a NAS, tools like *Syncthing* or *Rclone* allow you to automate backups within your local network, without using the Internet.


![Syncthing web interface showing shared folders and connected devices with their sync status, to automate backups](assets/fr/253.webp)


To automate backups to a cloud service, you can use integration software provided by the provider itself. One example is *Proton Drive*, which offers a synchronization client to automatically copy your local files to the cloud. You can also opt for more flexible software like *Duplicati*, which lets you schedule encrypted backups to numerous remote services (Dropbox, Google Drive, Proton Drive, FTP, WebDAV...).


![Duplicati dashboard with machines, backups, success rate, storage usage graph and backup alerts: scheduled backups](assets/fr/254.webp)


Remember also to test your backups regularly, i.e. to check that you can restore them. A backup is useless if it's corrupted, incomplete or illegible.


As well as ensuring the resilience of your data, it's equally important to protect access to it. In fact, resilience and security are often in tension: the more copies you make of your files, the more you increase their attack surface, and therefore the risk of an attacker gaining access to them. That's why encrypting your data is an essential step. Let's take a look at how to put it into practice.


### Full encryption of external disks and media


One of the pillars of personal computer security is the encryption of stored data. In particular, full encryption of media such as internal hard drives, USB sticks or external disks ensures that, even in the event of theft, loss or physical compromise of the equipment, no information can be read without the decryption key.


#### Why is it essential?


When a storage medium is not encrypted, simply plug it into any computer to gain immediate access to its contents. There are no barriers to protect files. This means that if your laptop is stolen, or if you lose a simple USB key, someone with malicious intent could access your personal documents.


Beyond the privacy issues at stake, your files can also represent a real security risk. Let's take a concrete example: if your backups contain a copy of your identity documents, an attacker could exploit them to impersonate you, open bank or crypto accounts in your name, or even take out bank loans in your name. This type of information leak can have serious consequences, both personally and professionally.


Full encryption is like a lock: as long as the password is not provided, the data remains unusable. Even an attacker equipped with specialized data recovery tools won't be able to extract anything without the key.


#### What technical solutions does your system offer?



- *Linux (Debian)*


Under Linux, the standard solution is LUKS (*Linux Unified Key Setup*). LUKS is an encrypted volume management system integrated into most distributions. When the system is first installed, you will generally be prompted to encrypt the entire computer disk. Of course, I strongly recommend that you activate this option. Once encryption is enabled, the system will ask for the password at every boot, even before the OS loads. This ensures that physical access to the disk cannot bypass security.

https://planb.academy/tutorials/computer-security/data/luks-13d9928b-08b1-478c-a1b4-67617978584a

If you wish to encrypt an external disk or USB stick, this can also be done from the command line or via the graphical Interface. The disk will have to be formatted, so all existing data will be lost if not backed up first.


**Via terminal**


Make sure you have the *cryptsetup* package installed:


```bash
sudo apt update
sudo apt install cryptsetup
```


Start by identifying your USB key with the following command:


```bash
lsblk
```


You should see a device like `/dev/sdb` with an associated partition, for example `/dev/sdb1`. Be careful to select the right disk, as it will be erased!


To encrypt the key, run the following command to initialize encryption:


```bash
sudo cryptsetup luksFormat /dev/sdb
```


Type "YES" in uppercase to confirm the operation, then choose and confirm a strong passphrase. This password will enable you to access your data: remember to make a backup, as without it, access to the key's data will be permanently lost.


![Ubuntu terminal running sudo cryptsetup luksFormat /dev/sdb: overwrite warning, YES typed, passphrase entered and confirmed](assets/fr/238.webp)


Unlock and open the volume:


```bash
sudo cryptsetup open /dev/sdb encrypted_usb
```


You'll need to enter your passphrase to unlock the volume. `encrypted_usb` is the name given to the decrypted volume.


![Ubuntu terminal: after luksFormat, sudo cryptsetup open /dev/sdb encrypted_usb asks for the passphrase to unlock the volume](assets/fr/239.webp)


Then format the decrypted partition. For a native Linux format:


```bash
sudo mkfs.ext4 /dev/mapper/encrypted_usb
```


Or, if you want compatibility with Windows:


```bash
sudo mkfs.vfat /dev/mapper/encrypted_usb
```


![Ubuntu terminal: sudo mkfs.ext4 /dev/mapper/encrypted_usb formats the unlocked volume in ext4](assets/fr/240.webp)


Mount the key for use:


```bash
sudo mkdir -p /mnt/usb
sudo mount /dev/mapper/encrypted_usb /mnt/usb
```


You can now access your key via the `/mnt/usb` directory, and read and write files just like on any other volume.


To disassemble and re-encrypt the key:


```bash
sudo umount /mnt/usb
sudo cryptsetup close encrypted_usb
```


You can then safely remove your USB key.


For future use of your USB flash drive:


```bash
sudo cryptsetup open /dev/sdb encrypted_usb
sudo mount /dev/mapper/encrypted_usb /mnt/usb
#### … you work on the usb …
sudo umount /mnt/usb
sudo cryptsetup close encrypted_usb
```


![Ubuntu terminal reopening the encrypted key: sudo cryptsetup open /dev/sdb encrypted_usb, then the mount command on /mnt/usb](assets/fr/241.webp)


If you wish, you can also automate this sequence using Python or Bash scripts.



**Via GNOME Disks:**


The other solution is to use the GNOME Disks software with its graphical Interface, which is often simpler than using the terminal. Normally, this utility is already pre-installed on Ubuntu. If this is not the case, you can install it manually with the following command:


```bash
sudo apt update
sudo apt install -y gnome-disk-utility
```


To open the software, go to Ubuntu's applications menu and search for "*Disks*". It's usually found by default in the "*Utilities*" directory.


In the left-hand column, locate your USB key. If a partition already exists, select it; if not, create a new one: click on the "+" button below the list of partitions.


![GNOME Disks with the 8.1 GB USB drive selected in the left column, its single FAT partition shown under Volumes](assets/fr/242.webp)


Then select the partition to be encrypted. Click on the cogwheel icon, then choose "Format Partition...".


![GNOME Disks, the cogwheel menu under the USB key’s partition open with Format Partition at the top](assets/fr/243.webp)


In the:


- In "Volume name", enter a name (e.g. `usb`);
- Select the "Internal disk for use with Linux systems only (Ext4)" format;
- Check the "Password protected volume (LUKS)" box.


![GNOME Disks Format Volume window: volume name usb, Ext4 type for Linux, Password protect volume (LUKS) box ticked](assets/fr/244.webp)


Enter and confirm a robust passphrase.


![GNOME Disks Set Password window, empty Password and Confirm fields to choose the LUKS volume’s passphrase](assets/fr/245.webp)


Confirm and wait for the partition to be completely formatted (all data will be deleted).


![GNOME Disks Confirm Details window warning that all data on the volume will be lost, with the red Format button](assets/fr/246.webp)


Once the process is complete, the partition appears with a small padlock. Select it, then click on the padlock to unlock it.


![GNOME Disks showing the USB drive as a locked 8.1 GB LUKS volume, with the padlock button to unlock it and the eject button](assets/fr/247.webp)


Enter the password, then click on "Unlock".


![GNOME Disks dialog Enter passphrase to unlock, with the Passphrase field and the Unlock button](assets/fr/248.webp)


The volume will be automatically mounted and accessible from your file manager, usually in the `/media/username/usb` directory.


![Ubuntu Files showing the unlocked usb volume mounted at /media/loic/usb, still empty, with its eject button on the left](assets/fr/249.webp)


To unmount the USB key and reactivate encryption, click the padlock icon again in GNOME Disks.


Finally, click on the arrow-shaped button in the top right-hand corner to eject the key cleanly from your PC. The next time you log on, Ubuntu should automatically detect your encrypted key and ask you for the password, without having to open GNOME Disks.


![GNOME Disks showing the USB drive as a locked 8.1 GB LUKS volume, with the padlock button to unlock it and the eject button](assets/fr/250.webp)



- **Windows:**


Under Windows, a native solution allows you to encrypt your disk. It's easy to activate: just go to the "*Privacy & Security*" settings, then tick the "*Device encryption*" box in the sub-menu of the same name. The recovery keys will then be automatically saved in your associated Microsoft account.


![Windows 11 Settings, Privacy & security, Device encryption page with the Device encryption switch On](assets/fr/251.webp)


If you're using a local account, or if your machine doesn't support this feature natively, you can set up *BitLocker* manually (Microsoft's proprietary encryption software). But there are also open-source alternatives such as *VeraCrypt*.


*VeraCrypt* is free, cross-platform software compatible with Windows, Linux and macOS. It can be used to encrypt an entire disk or partition, or to create a container file that acts as a secure virtual disk. VeraCrypt's Interface allows this volume to be mounted like a conventional disk, accessible only after authentication.


To learn more about this solution, please consult this complete tutorial :


https://planb.academy/tutorials/computer-security/data/veracrypt-d5ed4c83-7c1c-4181-95ea-963fdf2d83c5



- macOS :**


On macOS, system disk encryption is based on *FileVault*, a native feature accessible from the security settings. If your Mac is equipped with an Apple Silicon chip (M1, M2...) or a T2 chip, hardware encryption is already permanently enabled. However, activating FileVault adds an extra layer of security by encrypting the entire system volume.


![FileVault icon: a silver house with a safe dial, macOS’s built-in disk encryption](assets/fr/252.webp)


Once FileVault has been activated, you'll need to choose a recovery method in the event of password loss: either use your *iCloud* account, or generate a unique backup key. This key must be kept in a safe place, as its loss would render your data permanently inaccessible.

For external storage media (hard disks, USB sticks, etc.), encryption is performed using the disk utility. You will need to completely reformat the volume:

- Select the device, click on "*Delete*"
- Select the "GUID Partition Table" scheme
- Then choose an encrypted file system format (*APFS* or *Mac OS extended*)
- Choose a strong password
- Click on "*Delete*" then "*OK*" and encryption is complete

Once encryption is in place, the external drive can only be mounted by entering this password. The system will then decrypt it on the fly.

#### A few recommendations for your encrypted backups

Before encrypting a medium, you need to back up all the data it contains (unless it's empty, of course), as the encryption procedure generally erases the initial contents.

The choice of password is also very important: it must be long, complex and unique, as it is the only protection between your data and a malicious third party. You also need to make a backup, for example in a password manager, because unlike online services, there is no recovery mechanism. If you forget your password, the data is lost for good.

### Selective file encryption

In some cases, it is neither necessary nor practical to encrypt an entire hard disk or external media. In such cases, you can opt for selective encryption, which involves securing only certain files or directories containing sensitive data.

One of the best-known methods for encrypting files is to use GPG. This tool is based on asymmetric cryptography: you have a pair of keys, one public, which you can distribute freely to your correspondents, and the other private, which must remain strictly secret. Files are encrypted using the recipient's public key, but can only be decrypted using his or her private key.

This protocol is perfect for exchanging sensitive files securely with others, without sharing a password. For personal or occasional use, GPG also enables symmetrical encryption: the file is then protected by a unique password known only to you.

An excellent alternative is Cryptomator. This open source software allows you to create a safe: a special directory in which all files deposited are automatically encrypted. This safe can be synchronized with cloud services such as Dropbox, Google Drive or Nextcloud without the provider ever having access to the unencrypted data. The application is available on all operating systems, including Android and iOS, and requires no special technical skills to use.

https://planb.academy/tutorials/computer-security/data/cryptomator-84e52c76-2253-49fe-81da-e05e90c28d0d


![Cryptomator logo, a robot with a green shield, beside the app unlocking the “Family” vault stored in Google Drive](assets/fr/256.webp)


https://planb.academy/tutorials/computer-security/data/picocrypt-98c213bd-9ace-425b-b012-bea71ce6b38f

Finally, it is also possible to use VeraCrypt in container mode, which creates a file that acts as an encrypted archive, mountable like a disk.

Now that you've learned how to protect your personal data against loss and theft, the next chapter looks at another important aspect: how to prevent your personal files from becoming attack vectors through their metadata.

## Metadata cleansing

<chapterId>0869e92e-5488-4e8a-90e6-9b9d1c58a19b</chapterId>

Every time you create a digital file, be it a photo, office document, audio or video file, it contains metadata in the background. This information isn't directly visible when you open the file, but it's there, and can contain extremely sensitive elements.

### Why is metadata a risk?

Metadata is data attached to a file, the role of which is to provide contextual information about the content. In an image, this can include the date and time the image was taken, precise GPS coordinates, the model of camera or smartphone used, and sometimes even technical settings. In a text document, it can include the author's name, the company's name, the user's session ID, creation and modification timestamps, or even internal comments left during editing.

This metadata may seem harmless, but it can be used by malicious actors to identify the author of a file, physically locate a person, reconstruct events or habits, or even exploit software flaws based on the version of software used.

Let's take a concrete example: you post a supposedly anonymous photo on a forum. If you haven't removed the EXIF metadata, a single click can reveal the precise GPS coordinates of your home, the model of your phone and the exact date the photo was taken. Similarly, a PDF document sent anonymously may contain your full name in its properties.

That's why some media publishing and communication platforms automatically remove metadata from your photos. These include X (Twitter), Instagram, Signal and Session. On the other hand, other platforms don't remove metadata at all: this is the case with most online forums, many e-mail clients, or even when you publish directly on a website.

It's an essential reflex to adopt: as soon as a file leaves your private sphere, you need to think about cleaning up its metadata to avoid disclosing personal or sensitive information without your knowledge. Let's take a look at how to do this, depending on your operating system.

### On Linux (Debian)

#### Using ExifTool

The most complete and reliable means of managing and deleting metadata is the ExifTool, developed by Phil Harvey. It is compatible with a large number of file formats (JPG, PNG, PDF, MP3, DOCX...) and enables both display and removal of metadata.

- Step 1: Install ExifTool

To install it on a Debian distribution (Ubuntu), open a terminal and type the command:

```bash
sudo apt update
sudo apt install libimage-exiftool-perl
```

This package installs `exiftool`, which you can then use directly from the command line.


![Ubuntu terminal running sudo apt update then sudo apt install libimage-exiftool-perl to install ExifTool](assets/fr/259.webp)



- Step 2: **Viewing file metadata**


To view all the metadata contained in a file, use the following command:


```bash
exiftool name.webp
```


Replace `name.webp` with the real name of your file. Also make sure you're positioned in the directory containing this image. For example, if I have a photo of the Satoshi Nakamoto statue in the `/Downloads` directory, I can display its metadata by running the following command:


```bash
cd Downloads
exiftool Satoshi-Nakamoto-Lugano.webp
```


![Ubuntu terminal: exiftool on Satoshi-Nakamoto-Lugano.jpeg lists its metadata, file dates, type, resolution and image size](assets/fr/260.webp)


You'll then see a long list of attributes, potentially including:


- Date and time of creation
- GPS location
- Camera manufacturer and model
- The software used for editing
- Information about the author...


This gives you a complete overview of what you're about to publish or transmit.



- Step 3: Delete the metadata


To delete all unnecessary metadata from a file, use the command:


```bash
exiftool -all= name.webp
```


![Ubuntu terminal: exiftool -all= Satoshi-Nakamoto-Lugano.jpeg strips the metadata and reports 1 image file updated](assets/fr/261.webp)


This command automatically creates a copy of the original file with the metadata removed. The original is preserved with the `_original` extension added to its name.


![Ubuntu Files, Downloads folder: the cleaned Satoshi-Nakamoto-Lugano.jpeg next to the copy ExifTool kept with the _original suffix](assets/fr/262.webp)


If you don't want to keep the original, you can delete it with the command:


```bash
exiftool -all= -overwrite_original name.webp
```


If we look again at our file's metadata, we can see that all unnecessary or sensitive metadata has been removed.


![Ubuntu terminal: exiftool rerun after cleaning shows a shorter list, only basic file and image properties left](assets/fr/263.webp)



- Step 4: Clean up an entire directory


If you have several files to process in the same directory, you can use a generic command such as:


```bash
exiftool -all= *.webp
```


This deletes the metadata of all JPEG files in the current directory. You can adapt the extension to suit your needs (`*.webp`, `*.pdf`...).


![Ubuntu terminal: exiftool -all= *jpeg cleans every JPEG in the Downloads folder at once, 15 image files updated](assets/fr/264.webp)


#### Using MAT2


As an alternative to ExifTool, you can use MAT2 (*Metadata Anonymization Toolkit v2*).



- Installing MAT2:


```bash
sudo apt install mat2
```


![Ubuntu terminal running sudo apt install mat2, which pulls in metadata-cleaner and its Python dependencies](assets/fr/265.webp)


Once installed, you can use it from the command line like this:


```bash
mat2 fichier.pdf
```


![Ubuntu terminal: mat2 bitcoin-white-paper.pdf run in the Downloads folder, returning silently once done](assets/fr/266.webp)


By default, MAT2 does not modify the original file: it creates a cleaned-up version in the same directory with the `-clean` suffix added.


![Ubuntu Files, Downloads folder: MAT2 left bitcoin-white-paper.pdf untouched and created bitcoin-white-paper.cleaned.pdf beside it](assets/fr/267.webp)


To clean an entire directory, such as the `/Downloads` directory:


```bash
mat2 ~/Downloads/*
```


### Other platforms (Windows and macOS)


On Windows and macOS, there are several methods for removing metadata from your documents. In my opinion, the easiest is to use the open source software [ExifCleaner](https://exifcleaner.com/). This lightweight tool features a graphical Interface and can handle most file formats by simply dragging and dropping. By dropping one or more files onto the Interface, the software automatically removes unnecessary metadata and replaces the original files in the same directory. ExifCleaner is available for Windows, macOS and Linux.


It's extremely easy to use: just run the software, then drag and drop one or more files into the window.


![ExifCleaner window, in French, with no file selected: drag and drop images, videos or PDF files to remove their metadata automatically](assets/fr/257.webp)


Wait a few moments while the tool cleans up the metadata. Once the process is complete, you'll see a summary showing the initial and final metadata counts. All superfluous information will have been removed.


![ExifCleaner after the drop: Satoshi-Nakamoto-Lugano.jpeg went from 4 Exif tags before to 0 after](assets/fr/258.webp)


Cleaning up the metadata of the files you share is therefore a good practice to adopt when it comes to IT security. Thanks to the simple tools presented in this chapter, it's a habit you can easily implement on a daily basis.


We've come to the end of this section on securing your computer. In the next section, we'll be taking an in-depth look at one of your machine's most critical programs: the web browser. It alone centralizes a large proportion of your digital activities, making it a prime target in terms of both security and privacy.



# The browser: an OS within the OS

<partId>125c3d99-6aba-4050-bc7c-8543ef8587e4</partId>


## A brief history of browsers

<chapterId>ac6d2c23-5883-4564-b6a9-bc109b47f92c</chapterId>


The web browser is the software that allows you to access websites and content available on the *World Wide Web*. Its role is to interpret the languages used to create web pages, notably HTML, CSS and JavaScript, in order to display site content in a readable and interactive way. It acts as a Interface between the user and web servers, sending requests and receiving responses via the HTTP or HTTPS protocol.


But nowadays, the browser has become much more than just a piece of software: it's often the main interface in computing, especially for novice users. That is why it is sometimes considered as a "secondary operating system" within the actual operating system (which we studied in the first section of SCU202). Indeed, many tasks that used to be carried out using specialized local software are now performed directly online via the browser: entertainment, office work (word processing, spreadsheets, presentation), e-mail management, messaging, file storage and collaborative working.


Yet it has not always held this central role. The history of browsers is marked by cycles of innovation, technological competition, and sometimes monopolistic domination. Tracing this history will help us understand how browsers became so complex, and why their security is such an important issue today.


→ The browser is often mistakenly confused with the search engine. Yet the two are very different. The web browser is used to display websites, while the search engine (which can be accessed from the we browser) is used to find information online by indexing and classifying web pages.


### The birth and first browsers


The history of web browsers begins with the birth of the *World Wide Web*, invented by Tim Berners-Lee in 1989-1990. It's a system for accessing pages containing text, images, videos or links via the Internet, using a web browser. To make this new system accessible, in autumn 1990 he developed the very first browser, called "WorldWideWeb", which laid the foundations for browsing as we know it today. It allows both viewing and creating web pages, including an integrated HTML editor. To avoid any confusion between the browser and the Web itself, its name was later changed to "Nexus".


![WorldWideWeb, Tim Berners-Lee’s first browser and editor on NeXTSTEP, with its green W logo and the Info and navigation panels](assets/fr/093.webp)


In 1992, several other experimental browsers appeared. One of the most notable was Erwise, developed by four Finnish students for the Unix-based X Window System. It was the first browser to feature a graphical interface for this type of environment. Despite its technical merits, it suffered from a lack of funding and was not maintained after its first version. Other projects, such as ViolaWWW, also appeared during this period.


![Two early 1990s browsers: Erwise, the X Window browser by Finnish students, and ViolaWWW showing its Hypermedia Browser page](assets/fr/094.webp)


1992 also saw the creation of Lynx, the oldest web browser still maintained and in use today. It was developed by a team of students at the University of Kansas.


But it was in 1993 that the Web really entered a phase of rapid growth with the arrival of NCSA Mosaic. This browser was developed by Marc Andreessen and Eric Bina at the NCSA (*National Center for Supercomputing Applications*) in the USA. Mosaic is the first mainstream browser to seamlessly combine text and images in a single window. It can display images directly in web pages (GIF and XBM formats), representing an ergonomic breakthrough compared with text browsers such as Lynx. Mosaic also introduced support for forms, paving the way for true interactivity between the user and web servers. Mosaic was quickly ported to several operating systems (Windows, Mac, Unix), making it easy to distribute. Within a year, it became the standard tool for exploring the Web.


![NCSA Mosaic showing the NCSA home page, text and images mixed in one window, with Back, Forward and Reload buttons](assets/fr/095.webp)


In 1994, Marc Andreessen left NCSA and founded Netscape Communications with Jim Clark. A large part of the team who had worked on Mosaic joined him. Shortly afterwards, the company launches Netscape browser, a browser based on Mosaic's foundations, but with better performance and technical improvements. In 1995, Netscape innovated by introducing the JavaScript language, developed by Brendan Eich, which enabled web pages to become dynamic, i.e. capable of reacting to user actions without reloading the page.


![Netscape logo, a white N on a blue globe: the browser that led the early Web](assets/fr/096.webp)


Thanks to its ease of use, cross-platform compatibility and speed, Netscape browser quickly established itself as the standard for the emerging Web. By 1995, it held up to 90% of market share, marking the beginning of the first era of web browsers. This massive success soon triggered Microsoft to react, leading to the browser war.


### From browser wars to the age of monopoly


The meteoric success of Netscape browser in the mid-1990s was not lost on Microsoft, which quickly realized the strategic importance of the web browser in the future of computing. In August 1995, on the same day as the release of Windows 95, Microsoft launched the first version of Internet Explorer, initially based on a commercial license of the Spyglass Mosaic source code (a different commercial version of Mosaic from the one developed at NCSA).


The first version of Internet Explorer was still rudimentary, but Microsoft began an aggressive development policy. In 1996, with Internet Explorer 3.0, Microsoft began integrating its browser directly into the Windows operating system, eliminating the need for users to download a third-party browser. This integration was strengthened with Internet Explorer 4.0 in 1997, which introduced a new proprietary rendering engine called Trident. This engine considerably improves page display speed and integrates deeply with Windows interface.


![Microsoft Internet Explorer logo with the Windows flag, the browser bundled with Windows that won the browser war](assets/fr/097.webp)


Microsoft's strategy is based on several technical and commercial levers:


- native integration of Internet Explorer into Windows (preinstalled by default and uninstallable at the time);
- a free browser, compared to Netscape, which remained commercial until then;
- control of APIs and the operating system to favor their home browser in the Windows environment.


In the face of this competition, Netscape quickly lost ground. In less than three years, its market share dropped drastically. By the early 2000s, Internet Explorer held over 95% market share, making all other browsers almost marginal.


![Web browser market share chart, 1994 to 2005: Mosaic gives way to Netscape, then Internet Explorer passes 90% before Firefox appears](assets/fr/098.webp)


This virtual monopoly led to a major slowdown in innovation. With no serious competitor left, Microsoft allowed Internet Explorer's development to stagnate. Between IE6 (released in 2001 with Windows XP) and its subsequent version IE7 (in 2006), no major version were released, despite security vulnerabilities, CSS incompatibilities and non-compliance with W3C standards. This technological inertia held back Web modernization for several years, and forced developers to code specifically for Trident's bugs or erratic behavior.


Aware that it could no longer compete commercially, Netscape decided to release its source code to the community in 1998. This was the birth of the Mozilla project, which marked a turning point: the development of a free, standards-compliant browser, supported by an independent foundation.


The aim of this project is to completely rebuild the browser on new foundations, with a more modern rendering engine that will respect open Web standards. The aim was clear: to give back openness and interoperability to the Web, in the face of Internet Explorer's stranglehold. It was from this project that, a few years later, Mozilla Firefox was born.


### Technological renewal: Mozilla Firefox and Safari


After several years of stagnation due to the virtual monopoly of Internet Explorer, the web entered a phase of technological renewal in the early 2000s. This turning point was initiated by two major players: Mozilla and Apple.


In 2002, the Mozilla project, born from the release of Netscape's source code, launched a new browser: Phoenix, quickly renamed Firebird, then finally Firefox in 2004 to avoid naming conflicts. Firefox was based on a completely new rendering engine, called Gecko, designed to be fast, extensible and, above all, faithful to the Web standards defined by the W3C (*World Wide Web Consortium*). Unlike Trident, Gecko supports modern technologies such as CSS 2.1, DOM and SVG (*Scalable Vector Graphics*), along with enhanced security management.


![About page of Phoenix 0.1, the 2002 Mozilla browser later renamed Firefox, built on the Gecko engine](assets/fr/099.webp)


Firefox also introduced several innovations that would have a lasting impact on web browsing:


- a modular extension system, allowing users to easily add new features without touching the core of the browser;
- tabbed browsing, popular among the general public, although already present in older browsers like Opera;
- privacy tools such as pop-up blocking, an integrated password manager, and fine-tuning options for cookies and JavaScript.


Its light weight, flexibility and respect for standards quickly attracted advanced users, web developers and anyone seeking a more open alternative to Internet Explorer. By 2005, Firefox had surpassed 10% market share, a considerable achievement against a browser pre-installed on all Windows PCs.


Meanwhile, Apple was developing its own native browser for macOS. In January 2003, Safari was announced in beta (version 1.0 followed in June). It is based on WebKit, an open source rendering engine derived from KHTML, originally developed by the KDE project for its Konqueror browser. WebKit is appreciated for its lightness, speed and ease of portability. Apple introduced numerous internal optimizations, notably for JavaScript processing, which was becoming a key issue with the rise of interactive web applications.


![Safari compass icon, Apple’s WebKit browser launched in 2003](assets/fr/100.webp)


Safari became the default browser on all Macs starting with Mac OS X Panther (10.3), gradually replacing Internet Explorer for Mac, which Microsoft abandoned in 2005. WebKit will also be used later in many other browsers.


These initiatives revived technological competition, gradually weakening Internet Explorer's dominance, and paving the way for a new generation of browsers that are faster, more standards-compliant, and more focused on modularity, security and performance. Between 2006 and 2008, Internet Explorer slowly lost market share, while Firefox established itself as the main serious alternative. This context paved the way for the arrival of a new major player: Google Chrome.


### Market revolution: the arrival of Google Chrome


On September 2, 2008, Google announced the release of its own web browser: Google Chrome. At the time, Firefox was making progress and Internet Explorer was still dominant, but increasingly criticized for being slow, unstable and lagging behind modern standards. Google, which relies heavily on the web for its services (search, Gmail, Maps...), wanted a browser better suited to the era of complex web applications.


![Original Google Chrome logo beside the first 2008 Chrome new tab page with its Most visited thumbnails](assets/fr/101.webp)


Chrome was initially based on two technical pillars:


- the WebKit rendering engine, inherited from Safari and KHTML, for displaying HTML/CSS;
- a new JavaScript engine, called V8, written in C++ which compiles JavaScript code into machine instructions on the fly (JIT, for *Just-In-Time*), significantly boosting the performance of dynamic web applications.


But Chrome's real breakthrough comes from its multi-process architecture. Each tab runs in an isolated process, using a sandboxing technique that prevents a malicious page from compromising the entire browser. This isolation also improves stability: if one tab crashes, others remain functional. In addition to that is a minimalist, content-centric interface, with no menu bar, a combined address and search bar (*Omnibox*), and silent background updates.


Backed by Google's brand and a highly effective marketing campaign, Chrome rapidly gained market share. Its speed and ease of use won users over. In 2012, Chrome surpassed Internet Explorer in global market share for the first time.


![StatCounter line chart of browser market share since 2009: Chrome overtakes Internet Explorer around 2012 and stays near 65%](assets/fr/102.webp)


In 2013, Google announced a major strategic change: it would fork WebKit to create a new independent rendering engine, named Blink. This Fork is explained by technical and organizational differences with Apple, notably around the engine's architecture and the integration of experimental features. Blink became the exclusive engine for Chrome from version 28 onwards, and was later adopted by many other browsers: Opera (which abandoned Presto in 2013), Vivaldi, Brave, Microsoft Edge (since 2020), and others.


As of 2025, Google Chrome holds around 66% of the global market across all devices(computers, smartphones, tablets), according to StatCounter data. It is followed distantly by Safari (mainly on iOS/macOS), Microsoft Edge, and Firefox, whose market share continues to decline. Chrome's dominance has also extended into the mobile ecosystem via Android WebView (a system component used by thousands of applications), which also relies on Blink.


Chrome has profoundly redefined the performance, security and ergonomic standards of modern browsers, while raising new challenges in the centralization and standardization of Web technologies.


### The evolution of rendering engines: from Trident to Blink


The rendering engine is the core component of a web browser. Its main role is to interpret files received from a server (HTML, CSS, JavaScript, images, fonts...) to generate an interactive graphical interface. The rendering engine is like an interpreter between web languages and your screen, translating lines of code into a visually coherent, interactive and functional page.


In concrete terms, when you enter a URL in the address bar:


- The browser sends an HTTP request to the remote server;
- The server responds with an HTML document;
- The rendering engine analyzes this HTML, downloads the linked files (CSS, JavaScript, images...);
- It builds a "DOM" (*Document Object Model*) that represents the structure of the document;
- It applies CSS rules to calculate the presentation of each element (*layout*);
- It renders graphics using the graphics card and windowing system.


This whole process needs to be fast and fluid to deliver a good user experience, even on complex pages. This is precisely the role of the rendering engine.


Here's a historical overview of the main rendering engines that have shaped the evolution of the Web:


#### Trident (1997 - 2015)


Developed by Microsoft for Internet Explorer 4, Trident is the engine that dominated the web in the early 2000s, at the heart of the browser wars. Although innovative in its early days, it quickly fell behind in terms of compliance with W3C standards, leading to the appearance of many sites optimized solely for Internet Explorer.


Trident also presented security problems and a slow JavaScript engine. Web developers often had to write specific code to work around its bugs. Microsoft replaced it in 2015 with EdgeHTML, a more modern engine that failed to reverse the trend. Trident remains symbolic of an era when an engine could impose its own rules on the Web.


![Internet Explorer with its Trident engine displaying the late-1990s Yahoo! home page](assets/fr/103.webp "Source : pcworld.com")


#### Gecko (1998)


Designed by Netscape, then maintained by the Mozilla Foundation, Gecko powers the Firefox browser. From the outset, Gecko has been rigorous in its adherence to standards. It is written in C++ and supports numerous platforms.


Gecko has been the source of many innovations. However, its complex and historic code base makes certain evolutions slow.


In terms of market share, Gecko is now far behind Blink, since Firefox is the only major browser to use it. It is also marginally used by lesser-known and lesser-used browsers that are Firefox forks: Tor Browser, LibreWolf, Zen Browser, GNU IceCat, Waterfox... This makes Gecko a guarantor of diversity on the web, in the face of Blink's dominance.


![Gecko logo, a blue gecko: Mozilla’s rendering engine behind Firefox](assets/fr/104.webp)


#### KHTML (1998 - 2005)


Developed by the KDE project for its Konqueror browser, KHTML is a lightweight, modular and fast engine. Written in C++, it respects standards and offers a clean, well-documented base. It was this engine that Apple chose in 2001 to create WebKit. KHTML is thus the technical ancestor of Chrome and Safari.


![Astronaut meme “Wait, it’s all KHTML?” “Always has been”: Chrome, Safari, Edge, Brave, Opera and others all descend from KHTML](assets/fr/105.webp)


#### WebKit (2003)


WebKit is a Fork of KHTML launched by Apple to develop its own browser: Safari. It was first optimized for performance and integration with macOS, then used by Google Chrome when it was released in 2008. WebKit is based on two subcomponents:


- WebCore for HTML/CSS rendering ;
- JavaScriptCore (also known as "Nitro") for JavaScript code execution.


WebKit stands out for its speed and small footprint. On iOS, Apple has imposed its use on all browsers for reasons of security and energy efficiency: even Firefox or Chrome on the iPhone use WebKit under the hood.


![WebKit logo, a compass on stacked blue, yellow and orange layers: Apple’s engine behind Safari](assets/fr/106.webp)


#### Blink (2013)


Blink is a Fork of WebKit initiated by Google to equip Chrome (and Chromium), then rapidly adopted by Opera, Brave, Vivaldi, and even Microsoft Edge since 2020. Blink introduces more flexible governance than Apple's, enabling Google to rapidly experiment with new web APIs.


![Blue Chromium logo, the open source project whose Blink engine Google created](assets/fr/107.webp)


Today, Blink is the most widely used rendering engine in the world. However, this supremacy raises the question of a technical monoculture on the web, but we'll come back to that later.


#### EdgeHTML (2015 - 2020)


The successor to Trident, EdgeHTML has been designed by Microsoft to modernize Edge, with improved performance and compatibility. It incorporates some of Trident's code, but with a redesigned JavaScript engine. Despite these efforts, EdgeHTML struggled to convince users and web developers alike. In 2020, Microsoft decided to abandon EdgeHTML in favor of Blink, launching Edge Chromium, which became a Blink browser with a Microsoft interface layer.


![Blue “e” logo of the original Microsoft Edge, powered by the EdgeHTML engine from 2015 to 2020](assets/fr/108.webp)


The evolution of rendering engines reflects the history of the web: tensions between innovation and standardization, the domination of major players, attempts at more ethical or technical alternatives. Today, almost all browsers are based on Blink, with the notable exceptions of Firefox (Gecko) and Safari (WebKit).


### Blink dominates, Gecko struggles


Since the creation of Blink in 2013 and its widespread adoption across all Chromium-based browsers, this rendering engine has become dominant. By 2025, it powers not only Google Chrome, but also Microsoft Edge (since 2020), Opera, Brave, Vivaldi and many other  lesser-known browsers. Its dominance exceeds 80% market share on desktops, and especially on Android, where Chrome comes preinstalled.


This situation brings certain benefits: Blink is powerful and backed by major engineering teams (Google, but also Microsoft and others), and it evolves rapidly. Blink also contributes to a certain de facto standardization: web developers can target a single platform to reach almost all users. But this concentration also has serious structural drawbacks.


On the one hand, it marginalizes alternative engines, notably Gecko, used almost exclusively by Firefox. In 2025, Firefox will have less than 6% market share, which considerably limits its ability to make its voice heard in discussions on the evolution of web standards (W3C, WHATWG). Gecko is maintained by Mozilla, a nonprofit foundation with far fewer resources than Google. The engine remains competitive on certain technical aspects (notably privacy protection), but suffers from a lag in implementing certain modern APIs. And this phenomenon is part of a vicious circle: Gecko is less efficient, which leads to a drop in the number of users, which encourages developers to optimize their sites less for Gecko, so Gecko is less efficient... and so on.


![Mozilla Foundation dinosaur logo next to the current black and white moz://a logo: the nonprofit behind Firefox and Gecko](assets/fr/109.webp)


On the other hand, this centralization around Blink means that Google de facto controls the pace of evolution and the technical priorities of the web. However, its commercial interests (advertising, behavioral tracking, proprietary formats, etc.) may conflict with the principles of neutrality, interoperability and privacy historically defended by players like Mozilla.


What's more, growing reliance on a single engine raises systemic risk to the web ecosystem. If Blink introduces a regression, a bias or a flaw, the impact affects all users. Technological diversity plays a resilience role here, just as it does in operating systems and software architectures.


Today, Mozilla continues to play an essential role in the defense of an open web, respectful of privacy and freely accessible. Firefox remains one of the few major browsers not based on Chromium, and offers independent innovations. But its survival depends on its ability to maintain a sufficient user base and sustainable funding.


Blink's dominance is therefore not just a technical matter: it involves political, economic and social stakes in web governance. In this respect, promoting multiple rendering engine remains a good practice in favor of a more neutral, safer and more resilient web.


In the space of thirty years, the web browser has evolved from a simple viewing tool to a complex software platform, integrated into the very heart of our daily computing experience. Understanding this historical evolution clarifies the strategic importance of the browser in today's issues of security and digital sovereignty.


In the next chapter, We will provide an overview of browsers currently available, from traditional to futuristic, comparing their advantages and disadvantages to help you make an informed choice.


## Browser overview

<chapterId>4a9f71bc-8d76-4ce3-b983-2df1d6e47fb5</chapterId>


Having explored the history and evolution of browsers, we're now going to take a look at the main browsers available today. The choice of browser is not an insignificant one, especially if, as in our case, the priority is security, privacy and digital sovereignty. Each browser has specific advantages, but also weaknesses, often linked to their business model or technical choices.


The aim of this chapter is to help you choose the browser that best fits your needs. I've organized them by rendering engine, but the order doesn't reflect any kind of ranking.


### Blink-based browsers


#### Google Chrome


[Chrome](https://www.google.com/chrome/) benefits from rapid and continuous development, 	primarily led by Google. It is recognized for its high performance, speed, broad compatibility with modern web standards and a good integration of Google services.


![Google Chrome download page, “The browser built to be fast”, with a Download Chrome button and a usage statistics checkbox](assets/fr/110.webp)


However, from a security and privacy perspective, Chrome raises major concerns. By default, the browser collects a large amount of data on its users (browsing, searches, history...), which is used mainly for advertising purposes by Google. The ability to isolate cookies and trackers is limited by default, and total deactivation of tracking remains complex. Also, even if Chrome is technically secure (effective sandbox, rapid updates...), it remains under the control of a major player whose commercial interests are naturally incompatible with true digital sovereignty.


Another thing to consider is that because of this speed and complexity, Chrome consumes a huge amount of system resources, particularly RAM.


Google Chrome is based on the Chromium project, which is open source. However, Google adds a lot of proprietary code. Therefore it is not considered fully open source.


So I wouldn't recommend using Google Chrome, either personally or professionally (unless, of course, your business depends on the Google suite). In fact, there are some excellent alternatives to Google's services, both local and in the cloud. In particular, I invite you to discover the services offered by Proton :


https://planb.academy/tutorials/computer-security/communication/proton-mail-c3b010ce-254d-4546-b382-19ab9261c6a2

https://planb.academy/tutorials/computer-security/data/proton-drive-03cbe49f-6ddc-491f-8786-bc20d98ebb16

#### Brave


[Brave](https://brave.com/) is based on Blink (like Chrome), but differs radically in its privacy-centric approach. By default, Brave blocks ads and trackers, integrates *HTTPS Everywhere*, and offers advanced protection against fingerprinting and third-party scripts. Its business model is based in part on integrated privacy-friendly advertising, but this remains optional and easily deactivated.


Brave is based on Chromium and all its code is available on GitHub. Only minor parts are partially proprietary. Overall, Brave is very close to an open source browser.


![Brave new tab, in French: counters of blocked trackers and ads, bandwidth saved and time saved over a lake photo](assets/fr/111.webp)


Brave is a powerful alternative to Chrome, combining speed, enhanced security, improved privacy by default and an intuitive Interface. However, I wouldn't necessarily recommend it, simply because it's based on Chromium.


Even though many browsers (including Brave) are based on Chromium while claiming a privacy-oriented approach, an investigation carried out in 2024 revealed the integration, by default, of an API allowing Google to access sensitive information about the user's hardware (CPU, GPU, RAM), as well as his or her activity on Google services. This API, integrated as a non-deactivatable extension in Chrome, was also present in several derivative browsers such as Edge, Opera... and even Brave.


Although Brave has since deactivated this API, this case clearly illustrates the structural dependence of these browsers on Chromium, which remains a project deeply tied to the Google ecosystem. As a result, even privacy-oriented variants of Chromium cannot guarantee total independence or complete protection of user data.


→ "***fingerprinting***" in the context of internet browsing refers to the set of techniques that involve collecting and analyzing specific and sometimes unique information about your browsing environment, in order to recognize and track you on different websites, without resorting to explicit identifiers such as cookies. This information may include:


- Your IP address,
- Your Internet service provider,
- Your geolocation,
- Your browser and its properties,
- Your operating system,
- Your software version,
- Installed fonts,
- Your screen resolution and size,
- Color depth,
- Your time zone and language,
- HTML5 canvas,
- Graphic rendering analysis,
- Your browser extensions,
- etc...


To check whether your browser fingerprint makes you unique or if you blend in with the crowd, you can use the following site: https://amiunique.org/


#### Vivaldi


[Vivaldi](https://vivaldi.com/), founded by the former CEO of Opera, is targeting advanced users looking for a deeper personalization and advanced features such as side panels, an advanced tab manager and integrated note-taking.


In terms of security, Vivaldi includes several features for blocking trackers and ads, but these protections remain slightly weaker than Brave. It is also less transparent in certain respects, as its source code is only partially open source. Nevertheless, it offers an interesting alternative, less focused on strict privacy than Brave, but more so than Chrome or Opera.


![Vivaldi on desktop and phone: workspaces, side panel, Speed Dial tiles and built-in Notes, Calendar and Mail](assets/fr/112.webp)


#### Opera


[Opera](https://www.opera.com/) is a Long standing browser, having been around since 1995. It now uses Blink after abandoning its proprietary engine (*Presto*). It has a modern interface and some innovative features.


However, in terms of privacy, Opera is highly controversial: it has been owned by a Chinese company since 2016, raising questions about the possible exploitation of user data. Opera includes an integrated VPN (proxy rather than a trued VPN), but the privacy policy is unclear about log management. Opera is also a proprietary browser. It is therefore not recommended, especially when privacy is a priority.


![Opera website, “Your personal browser”, with Download now buttons and a banner for Opera Air](assets/fr/113.webp)


#### Specialized browsers


Blink-based browsers also include a number of more marginal browsers, often designed to meet specific use cases:



- **Arc**:


Developed by The Browser Company, [Arc](https://arc.net/) offers a radically different approach to the user interface. It replaces traditional tabs with a system of "*spaces*", a unified sidebar, and integrates creative tools such as annotatable captures and a simple site editor. The emphasis is on usability, visual customization and fluidity of use, making this a tool favored by some professionals.


From a technical point of view, Arc is based on Chromium, but remains proprietary software. It offers no transparency on data collection, and its privacy policy remains unclear, particularly when it comes to telemetry and synchronization in the cloud. It should therefore be avoided from a digital sovereignty perspective.


![Arc browser: tabs and folders in a sidebar instead of a tab bar, next to a conference web page](assets/fr/114.webp)



- **Polypane** :


[Polypane](https://polypane.app/) is aimed specifically at front-end developers and UX designers. Its main function is to simultaneously display several instances of the same site on different screen resolutions, in order to test the *responsive* behavior of an interface in real time. It also offers accessibility tools, HTML/CSS validators, color-blind simulators and performance metrics.


Polypane is a proprietary, paid proprietary browser based on Chromium, which makes it ideal for occasional professional use. It is not suitable for everyday browsing, and its privacy policy is in line with commercial software, with no particular guarantees.


![Polypane website, “The browser for ambitious web devs”, with synced viewports, emulation and accessibility tools](assets/fr/116.webp)


### Gecko-based browsers


#### Mozilla Firefox


[Firefox](https://www.mozilla.org/firefox/new/) is the most prominent browser using the Gecko rendering engine. Developed by the Mozilla Foundation, Firefox stands out for its clear privacy policy: enhanced tracking protection, advanced options for blocking third-party cookies, isolated tab containers, and integration of security-focused extensions.


Mozilla is a not-for-profit organization, which gives it relative independence from purely commercial interests, even if it remains heavily dependent financially on partnerships with Google. The latter largely funds the Mozilla Foundation, officially so that its search engine remains the default in Firefox, and thus maintains its market share. Unofficially, this strategy enables Google to maintain a form of controlled competition: by supporting Mozilla, Google retains a minimal competitor, which mitigates accusations of abuse of dominant position and limits the risk of regulatory sanctions.


![Firefox new tab page with a Google search bar and shortcuts to Plan B Network, decouvrebitcoin and bitcoin](assets/fr/117.webp)


Firefox is an open source browser, distributed under the MPL (*Mozilla Public License*). Its code is totally free, modifiable and redistributable, and is the subject of numerous external contributions.


Firefox remains a benchmark for security and privacy, despite lagging slightly behind Blink-based browsers in certain performance areas. It can be a very good browser, as long as it is configured properly.


https://planb.academy/tutorials/computer-security/communication/firefox-11814cec-3415-4ed9-a06e-f6fda5c9510f
#### Tor Browser


[Tor Browser](https://www.torproject.org/download/) is a browser based on Firefox ESR. It is one of the most robust solutions for online anonymity. It redirects traffic through the Tor network, thus preventing any direct correlation between the user and the web destination.


https://planb.academy/tutorials/computer-security/communication/tor-browser-a847e83c-31ef-4439-9eac-742b255129bb

The downside is a significant reduction in performance (high latency) and limited compatibility with certain websites. Tor Browser is ideal for sensitive activities (journalism, activism...), but less suited to ordinary everyday use.


![Tor Browser new tab, “Explore. Privately.”, with a DuckDuckGo search bar and the Onionize switch](assets/fr/118.webp)


#### Mullvad Browser

[Mullvad Browser](https://mullvad.net/en/browser) is the result of collaboration between the Tor Foundation and Mullvad VPN. It is based on the Tor browser, which is itself derived from Firefox ESR. Mullvad Browser is designed to maximize user privacy. By default, it includes advanced protection against fingerprinting, trackers and third-party scripts.

https://planb.academy/tutorials/computer-security/communication/mullvad-browser-a16c13d6-8bf9-4cb5-9aa0-85411a9cda0e

It has most of the security and privacy features offered by Tor Browser, with one difference: it doesn't redirect traffic via the Tor network. To avoid IP address leaks, you can use it in combination with a VPN (ideally, Mullvad VPN).

https://planb.academy/tutorials/computer-security/communication/mullvad-968ec5f5-b3f0-4d23-a9e0-c07a3e85aaa8

Mullvad Browser is an excellent solution if you're concerned about your privacy, whether you're a beginner or an advanced user.


![Mullvad website, “Free the internet with the Mullvad Browser”, a browser built with the Tor Project to fight tracking](assets/fr/119.webp)


#### Librewolf


[LibreWolf](https://librewolf.net/) is a Firefox-based browser designed to offer an even higher level of privacy. It removes all features that could compromise privacy, such as telemetry, Mozilla services integration and the Pocket service.


By default, LibreWolf activates Firefox's advanced security settings (such as strict tracking protection mode) and disables DRM support. The project is entirely open source, community-based, and does not rely on any funding from private enterprise. I recommend it if you're looking for a "hardened" Firefox, with maximum control over your data.


![LibreWolf new tab, in French, dark theme, DuckDuckGo search by default and the uBlock Origin icon in the toolbar](assets/fr/115.webp)


https://planb.academy/tutorials/computer-security/communication/librewolf-1783e9dc-9d41-4449-a3cf-ed116849057c

#### Zen Browser

[Zen Browser](https://zen-browser.app/) is a free and open source browser based on Firefox (Gecko engine), launched in 2024. Its aim is to offer a modern, elegant, highly customizable and above all privacy-centric browsing experience, without dependence on Chromium.

Zen stands out for its radical approach to interface and usability, largely inspired by the Arc browser, yet emancipated from it by its open-source nature and Gecko engine. It includes :

- A minimalist, modular interface, with a vertical sidebar for tabs, a split view, and a *workspace* system for grouping sets of tabs by project;
- A system of customizable interface templates (*Zen Mods*) that can be used to deeply modify the browser's appearance;
- An original function called *Glance*, which opens a link in a lightweight temporary window, avoiding the clutter of tabs...

Zen also supports Firefox extensions, as well as synchronization via a Mozilla account.

From a security and privacy point of view, Zen features native blocking of third-party trackers. The browser does not collect any data itself, and it also allows Mozilla telemetry to be disabled. It also automatically rejects obsolete or non-compliant SSL certificates.

Zen Browser is an interesting alternative if you're looking for a Gecko browsing environment that's free, innovative, uncluttered and respectful of your privacy.

https://planb.academy/tutorials/computer-security/communication/zen-browser-f1afc500-1933-409a-a2b7-b6c1c43ec285

### WebKit-based browsers

#### Safari

The main browser still using the WebKit rendering engine (not a fork like Blink) is Safari. [Safari](https://www.apple.com/safari/) is Apple's exclusive browser for macOS. It offers excellent integration with the Apple ecosystem, high performance, and now includes stronger protections against tracking and fingerprinting.

However, Safari remains closed, limited to macOS for its desktop version, and dependent on the Apple ecosystem. While Apple has a strong privacy policy, with its business model based primarily on hardware sales rather than advertising, it remains unclear about certain internal practices.

Here, we're focusing on desktop browsers, but it's important to note that on iOS, Apple requires all browsers to use the WebKit rendering engine (a constraint that may soon change, however, as a result of certain European regulations). This means that browsers such as Chrome, Firefox or Brave must, on iOS, offer an application based on WebKit, and not on their usual rendering engine.


![Safari on Mac, iPhone and iPad, its Privacy Report showing how many trackers were stopped from profiling the user](assets/fr/120.webp)


#### Orion


An interesting alternative to Safari is [Orion](https://kagi.com/orion/), a modern browser designed exclusively for the Apple ecosystem, and also based on WebKit. Its aim is to offer a fast, lightweight and deeply privacy-respecting alternative, without compromising on advanced features.


Orion differs from Safari in several technical respects:


- It adopts a strict zero telemetry policy: no data is collected or transmitted by default, including during initial installation;
- It includes an ad and tracker blocker enabled by default, comparable in effectiveness to *uBlock Origin* in most cases;
- It natively supports the installation and use of Chrome and Firefox extensions natively on macOS ;
- Useful tools include *Focus* mode(interface-free navigation), low-power mode and vertical tab management.


Orion is entirely developed by the Kagi team (known for its ad-free search engine). Its development is funded solely by its users via the *Orion+* subscription, which gives access to a number of advantages.


https://planb.academy/tutorials/computer-security/communication/orion-browser-a5f225d4-946f-425a-8d8e-3a3ec0174a76
### Browsers without rendering engines


Finally, I'd like to end this overview with a much less known and very marginal alternative: text-mode browsers, the best-known of which is [Lynx Browser](https://lynx.invisible-island.net/).


Lynx is the oldest web browser still maintained (1992). It operates exclusively in text mode and is used directly in a terminal, without any graphical interface. Technically, Lynx doesn't support JavaScript, CSS or images, which eliminates any active code execution in web pages. It only interprets raw HTML code, which it renders as structured text.


This radically minimalist approach makes it one of the most secure browsers: no malicious script can run, no intrusive advertising is displayed, and no data leaks via modern mechanisms (canvas fingerprinting, JavaScript trackers, etc) is possible.


![Lynx in an Ubuntu terminal, browsing kernel.org as plain text: links and release list, no images or scripts](assets/fr/121.webp)


This model obviously has major limitations: total absence of graphical rendering, impossibility of using the majority of modern websites (many of which depend on JavaScript) and austere ergonomics intended for experienced users.


Lynx can still be interesting in certain very specific contexts:


- Audit raw HTML web pages, without JavaScript or CSS execution;
- Browsing in minimalist environments;
- Browsing in ultra-secure environments;
- Browsing on very slow or unstable networks;
- Automation or scraping.


### Which browser to choose?


For users who prioritize security and privacy by default, without having to manually modify numerous settings, and who are looking for a general-purpose browser on a daily basis, the best choices in my opinion are LibreWolf and Mullvad Browser. In the same category, Firefox, with a few settings adjusted, is also a solid choice. As you can see, I prefer the Gecko rendering engine for many reasons, even if it is currently lagging behind Blink in terms of performance.


Firefox is also a very good option as a general-purpose browser, as long as it is properly configured to enhance privacy.


For an even higher level of anonymity, at the cost of reduced performance, Tor Browser remains the best solution.


Chrome, despite its popularity, cannot be recommended as part of a digital sovereignty approach, as Google systematically places its commercial interests above any real protection of privacy. That's why I don't recommend using it.


Today, your choice of browser plays an important role in your online security and privacy. So take the time to identify the one that best suits your risk profile and priorities.


Here's a quick summary to help you make your choice (bear in mind, however, that this comparison may have evolved over time since SCU202 was written, and evaluation of the interface and its features is primarily a matter of personal appreciation):


| Browser      | Privacy | Speed | Features | Interface | Open source | Resource consumption |
| --------------- | --------------- | ------- | --------------- | --------- | ----------- | ----------------------- |
| Google Chrome   | 🔴              | 🟢      | 🟢              | 🟢        | 🔴          | 🔴                      |
| Brave           | 🟡              | 🟢      | 🟢              | 🟢        | 🟢          | 🟡                      |
| Vivaldi         | 🟡              | 🟢      | 🟢              | 🟢        | 🔴          | 🟡                      |
| Opera           | 🔴              | 🟢      | 🟢              | 🟢        | 🔴          | 🔴                      |
| Arc             | 🔴              | 🟢      | 🟢              | 🟢        | 🔴          | 🟡                      |
| Polypane        | 🟡              | 🟡      | 🟢              | 🟡        | 🔴          | 🔴                      |
| Mozilla Firefox | 🟡              | 🟡      | 🟢              | 🟢        | 🟢          | 🟡                      |
| Tor Browser     | 🟢              | 🔴      | 🟢              | 🟡        | 🟢          | 🔴                      |
| Mullvad Browser | 🟢              | 🟡      | 🟢              | 🟡        | 🟢          | 🟡                      |
| Safari          | 🟡              | 🟢      | 🟢              | 🟢        | 🔴          | 🟡                      |
| Lynx            | 🟢              | 🟢      | 🔴              | 🔴        | 🟢          | 🟢                      |
| LibreWolf       | 🟢              | 🟡      | 🟢              | 🟡        | 🟢          | 🟡                      |
| Orion           | 🟡              | 🟢      | 🟢              | 🟢        | 🔴          | 🟢                      |
| Zen Browser     | 🟢              | 🟡      | 🟢              | 🟢        | 🟢          | 🟡                      |

In the next chapter, we'll take a look at the best practices for surfing the web safely, while minimizing the exposure of your privacy.


## Best practices in web use

<chapterId>ded47ada-0569-4e63-b668-0da042e691d5</chapterId>


In the previous chapter, we went throught the details of the main browsers currently available, along with their advantages and disadvantages in terms of security and privacy.


However, even the most secure browser isn't enough: how you use it remains crucial to protecting your digital security. In this chapter, we take an in-depth look at the essential best practices for minimizing the risks associated with everyday web use.


### Keeping your browser updated


The web browser is one of the most exposed software components in a computer system. Unlike most other programs, it processes dynamic content from the Internet in real time, which is fundamentally unreliable. When a website is loaded, the browser executes remote code, which interacts directly with your system via the rendering engine.


This technical complexity, combined with a massive attack surface, makes the browser a priority target for attackers. Critical flaws in rendering engines (such as Blink or Gecko), image analysis libraries or memory managers can enable so-called "zero-click" attacks (simply visit a booby-trapped site and your machine is compromised), or "zero-day" attacks (vulnerability unknown to the vendor).


To reduce these risks, browser publishers release very frequent, often weekly, updates that correct these vulnerabilities as soon as they are identified. These patches are not limited to interface or performance improvements: they actively block real, documented attack vectors.


![Firefox settings searched for “firefox updates”: the Firefox Updates section shows the installed version 138.0.3](assets/fr/129.webp)


It is therefore imperative:


- enable automatic updates for your browser and manually check regularly that no updates are available;
- or, if you're using a manually packaged version (e.g. via `apt`, `flatpak` or `snap` on Linux), regularly update the whole system via your package manager.


To manually check the version and trigger an update:


- in Firefox: `Menu > Settings > Firefox Updates`;
- command line under Linux (`apt` packages):


```bash
sudo apt update && sudo apt upgrade firefox
```


Updating your browser, software and operating system is one of the first concrete steps you can take in cybersecurity.


### Use strong, unique passwords


When it comes to web security, one of the most common (and dangerous) mistakes is reusing passwords across multiple sites. This practice causes a dangerous domino effect: if a single service is compromised (database leak, phishing, brute force attack...), the attacker can then test the same password on other platforms, gaining access to critical accounts such as your e-mail, bank accounts or workspaces.


The first principle when it comes to passwords is not to reuse them. Each online account should be protected by a unique password, completely distinct from the others. Having a unique password for each account isolates potential attacks and limits their impact.


For example, if you use the same password for a video game platform and for your email account, and this password is compromised via a phishing site linked to the gaming platform, the attacker could then easily access your email account and take control of all your other online accounts.


The second essential principle is having a  strong password. A password is considered strong if it is difficult to brute force, i.e. to find by trial and error. This means your passwords should be as random as possible, long, and include a variety of characters (lower case, upper case, numbers and symbols).


Applying these two password security principles (uniqueness and strength) can prove difficult on a day-to-day basis, as it's virtually impossible to memorize a unique, random and robust password for all our accounts. This is where the password manager comes in.


A password manager securely generates and stores strong passwords, allowing you to access all your online accounts without having to memorize them individually. You only need to remember one password, the master password, which gives you access to all your passwords stored in the manager. Using a password manager strengthens your online security, as it prevents the reuse of passwords and systematically generates random passwords.


https://planb.academy/tutorials/computer-security/authentication/bitwarden-0532f569-fb00-4fad-acba-2fcb1bf05de9

https://planb.academy/tutorials/computer-security/authentication/keepass-f8073bb7-5b4a-4664-9246-228e307be246

Using a password manager has a number of advantages: it simplifies your daily life by eliminating the need to memorize a multitude of passwords, and minimizes the main authentication weakness: the user themselves.


When it comes to authentication, the use of a password manager must be complemented by a two-factor authentication (2FA) solution, to be used on all accounts that support it. Ideally, you should use a specialized application, or even better, a physical device such as a Yubikey.


https://planb.academy/tutorials/computer-security/authentication/ente-auth-1928e65a-3b43-40f3-9efd-457ee2d79bb9

https://planb.academy/tutorials/computer-security/authentication/trezor-u2f-fido2-41d2939e-69b9-4c2e-b836-a2b09de58051

https://planb.academy/tutorials/computer-security/authentication/ledger-fido-u2f-59f8105b-a0cc-4aff-bc56-048a6a42d39f

https://planb.academy/tutorials/computer-security/authentication/security-key-61438267-74db-4f1a-87e4-97c8e673533e

### Using a VPN


A VPN (*Virtual Private Network*) is a tunneling tool that encrypts network traffic between your device and an intermediary server. This server acts as a gateway, redirecting all your connections to the Internet. As a result, your ISP only sees encrypted traffic destined for the VPN, and the sites you visit only see the VPN server's IP address, not yours.


There are several advantages to using a VPN. It protects your browsing on insecure networks (such as public Wi-Fi in airports or hotels, for example), by preventing third parties from intercepting your data. It also hides your real IP address, which can be useful for avoiding basic tracking, or simulating a connection from another country. Last but not least, a VPN is a tool to circumvent censorship. In environments where access to certain content is blocked at ISP level, redirecting your traffic to a VPN server located in an unfiltered country allows you to regain free access.


![Diagram without and with a VPN: unencrypted traffic via the Internet Service Provider, versus an encrypted tunnel from VPN client to VPN server](assets/fr/128.webp)


On the other hand, contrary to popular belief, a VPN does not provide anonymity. The VPN provider knows your real IP address, can record your connections, and becomes a trusted third party. You delegate your entire online activity to them. If the provider is malicious, subject to binding legal obligations or technically negligent, your data may be exposed.


What's more, a VPN offers no protection against malware, JavaScript tracking or third-party cookies. If you're logged into your Google or Facebook account, using a VPN won't prevent these platforms from accurately identifying you. VPNs don't filter content either, and won't prevent a booby-trapped page from attacking you via a browser vulnerability.


Also, VPN tools should not be confused with the Tor network, which is a decentralized network of encrypted relays to guarantee much stronger anonymity. Tor is slower, but far more robust against global surveillance than a VPN.


A good VPN should have a clear no-logging policy, offer modern technologies (notably WireGuard), allow anonymous use of the service and offer an open source or publicly audited technical base. With this in mind, I recommend tools such as Mullvad or IVPN.


https://planb.academy/tutorials/computer-security/communication/mullvad-968ec5f5-b3f0-4d23-a9e0-c07a3e85aaa8

https://planb.academy/tutorials/computer-security/communication/ivpn-5a0cd5df-29f1-4382-a817-975a96646e68

https://planb.academy/tutorials/computer-security/communication/mozilla-vpn-f55903d4-aece-4d59-b193-2eb073e59b67

High-profile VPNs should be avoided. Despite their aggressive marketing, they remain centralized commercial services, often based in less protective jurisdictions, and rarely transparent about their actual technical operation.


### Regularly clean history and cookies


Every website you visit records session data locally on your computer, of which there are two main types: browsing history and cookies.


The history is a simple local database that lists all the sites visited, with their date, title and sometimes the time they were viewed. It makes it easy to find a previously opened page. But on the other hand, it exposes all your online searches to anyone with access to your session (including malicious software, or an inquisitive relative).


Cookies, on the other hand, are small files stored by the browser at the request of websites. They are used to remember your session (e.g. to stay connected to a site), store your preferences, or track your behavior for statistical purposes. Some cookies are functional (i.e. necessary for a site to function properly), while others are third-party (placed by advertising agencies or trackers on visited pages). The latter enable cross-site tracking, sometimes over years, by cross-referencing your browsing habits to establish an advertising profile.


Regular cleaning of this local data is a simple but effective way of limiting tracking and preserving your privacy. Most browsers offer options for:


- either to delete this data manually (in the settings);
- either to automate deletion each time you close the browser, or for a set period of time (I recommend this option);
- either to launch temporary sessions via a private browsing mode (more on this in the next section).


In Firefox, for example, you can configure automatic deletion via Settings > Privacy & Security.


However, keep in mind that simply deleting cookies is not enough to guarantee your privacy: other, more advanced tracking techniques exist, such as fingerprinting (a unique fingerprint of your browser, your hardware, your IP, your usage...), which require additional measures to circumvent:


- Use a browser offering native fingerprinting resistance: Tor Browser and Mullvad Browser are the best for this, otherwise, other fairly good options are LibreWolf or Firefox with manual hardening;
- Limit or block JavaScript whenever possible;
- Avoid non-essential extensions;
- In general, adopt a commonplace, consistent profile, to blend in better and limit the possibilities of identification.


### Understanding private browsing


The private browsing mode, available in all modern browsers (Firefox, Chrome, Brave, Safari...), is often misunderstood. It is neither an anonymizing tool, nor a protection against online tracking. This mode merely limits the recording of local data on your computer during the active session.


In concrete terms, when you open a window in private browsing:


- browsing history won't be stored locally on your device;
- cookies created during the session will be automatically deleted when the window is closed;
- form data (filled-in fields, passwords) will not be saved;
- temporary files linked to web pages will be deleted after closing.


However, this mode does not hide your activity online: the websites you visit still see your public IP address, can still exploit fingerprinting techniques, and your ISP, or anyone on your local network, can still see the sites you visit.


So it's essential not to confuse private browsing with anonymity. For enhanced protection of your online privacy, you need to use complementary tools such as Tor or a good VPN, depending on the level of threat.


![Firefox New Private Tab: the notice says history is cleared when private windows close, but this doesn’t make you anonymous](assets/fr/127.webp)


### Identifying and avoiding phishing and social engineering


Phishing is a form of social engineering used to trick users into revealing sensitive data without their knowledge: login details, credit card numbers, access codes, confidential documents. This threat is not based on a technical flaw, but on psychological manipulation, exploiting the user's trust, haste or lack of knowledge.


In most cases, the attack consists of imitating the appearance of an official site (bank, messaging service, administration, online store, etc.) through a fake website with a disguised URL. Users receive a fraudulent link by e-mail, SMS or messaging apps, and, believing they are interacting with the real site, enter their login credentials.


To avoid these attacks when browsing online, it is important to follow certain basic practices:



- **Analyze the URL**: attackers often use addresses very close to the original (e.g. `micr0soft-support.com`, `paypal-verif.net`, etc.). Some also substitute visually similar characters, exploiting Unicode characters. Check that the address corresponds exactly to the expected site, with no suspicious prefixes or suffixes.



- **Avoid shortened links**: services such as `bit.ly` or `t.co` can mask the final address. If you receive a shortened link, be suspicious or use a URL expansion service to check its destination.



- **Beware of alarmist messages**: phishing attempts often exploit strong emotions (urgency, threat, reward, curiosity...). An e-mail claiming that your account is about to be blocked or that a parcel cannot be delivered is naturally suspicious.



- **Never transmit sensitive information via a received link**: A legitimate institution will never ask you for a password, authentication code or  a scanned copy of your ID via a simple e-mail or SMS.


And here are a few preventive measures you can implement directly in your browser to minimize the risk of phishing :



- **Access critical sites via your bookmarks**: 


For important services (related to banking, tax authority, e-mail, etc), and more generally for all the sites you use on a regular basis, save the official URL in your bookmarks and never use a search engine or an external link to get there.


Have you received an e-mail from the tax office containing a link? Don't click on it. Instead, go directly to your personal space using the URL you've saved in your bookmarks. Nowadays, all modern browsers offer a bookmark bar with the option of organizing your links into folders. Take the time to do this once, carefully checking the URL and SSL/TLS certificate, and you'll be able to browse more securely.



- **Respect good authentication practices** :


It is also essential to follow good authentication practices to limit the potential impact of a phishing attack. The two most important rules are using unique passwords for each service and enabling 2FA.


Let's take an example: if an attacker manages to obtain the password to your Steam account, but you use a different password for each of your accounts, he won't be able to access more sensitive services like your e-mail or banking. And if you've activated two-factor authentication (2FA), then even with the password, the attacker won't be able to log in, since he won't have access to your TOTP application (like Authy, Google Authenticator...).


In addition to these measures, the use of a good password manager as a browser extension can also protect you against fake websites. Indeed, most of these extensions will detect a suspicious URL and refuse to auto-fill your credentials, or even notify you of it, which will prevent you from inadvertently exposing your access details.



- **Inspect SSL/TLS** certificates:


The padlock icon in the address bar indicates an encrypted connection, but does not guarantee the site's legitimacy. Click on it to examine the certificate (organization, domain, certification authority). his can be helpful if you have doubts about a website's URL.


Phishing only works if you click too quickly. For every link you receive, develop a habit of systematically verifying, even for a site you know. Taking your time to carefully examine and verify URLs, even familiar ones, is one of the best defenses against this type of attack.


### Check installed extensions


Browser extensions are modules that add features (ad blocking, translation, note-taking, password manager, Bitcoin Wallets, etc). They run directly in the browser environment and can access all or part of the pages you visit. This makes them powerful, but also potentially dangerous.


A malicious or compromised extension can intercept your personal data, read the content, inject code into web pages or even execute JavaScript in the background. Some extensions retain permanent access to open tabs or browsing history, far beyond what is necessary for their operation. 


To limit these risks, install only extensions from official sources (Mozilla Add-ons), always check the permissions requested, and keep their number to a strict minimum. Delete extensions you no longer use, and beware of clones.


Regular checking of your extensions is an important part of keeping your browser secure.


### Separate your web uses


Activity compartmentalization is an important practice for limiting the scope of a compromise on the web. It consists in technically separating your different uses of the internet: personal, professional, private or sensitive browsing.


The aim is simple: to prevent an incident involving a specific activity (such as a cookie leak, an attack or session theft) from contaminating your entire digital environment. Several methods can be used, alone or in combination:



- **Use several distinct browsers**: for example, Firefox for personal use, Tor or Mullvad for sensitive activities, and Chromium for professional tasks. Each browser uses its own storage instance, which totally isolates cookies, sessions and extensions. This also allows you to tailor browser settings to your specific use cases.



- **Create multiple profiles within a single browser**: some browsers allow you to create independent profiles, each with its own history, sessions, extensions and settings. This is a slightly less restrictive solution than using several separate browsers, but is still less effective.



- **Use built-in containers**: Firefox offers the [Multi-Account Containers] extension (https://addons.mozilla.org/en-US/firefox/addon/multi-account-containers/), which lets you open separate tabs, each with its own login and cookies. You can also automatically assign certain sites to a specific container, to keep them separate each time they're opened.


![Firefox Browser Add-ons page for the Firefox Multi-Account Containers extension, with its Add to Firefox button](assets/fr/126.webp)



- **Use an isolated system environment**: For particularly sensitive uses, you can also run your browser within a virtual machine or Docker container, to keep it completely separate from your main environment.


### Limit websites granted permissions


Modern browsers allow sites to request access to sensitive resources on your device, such as the camera, microphone, geolocation or system notifications. These features are useful for certain applications (videoconferencing, interactive maps...), but they also open the door to abuse if poorly controlled.


When a site asks you for access to one of these resources, the browser displays a pop-up prompt that you must accept. However, if you accept it once without realizing, this permission may remain persistently active for all your future visits to this site. This means, for example, that a site could activate your microphone or camera again without asking you, if you have not manually revoked this right.


For added security:


- Grant permissions only when strictly needed for legitimate feature;
- Prefer the "allow once" option if available;
- Manually revoke permissions granted via browser settings on a regularly.


![Firefox Settings, Privacy & Security, Permissions section: Settings buttons for location, camera, microphone, notifications and more](assets/fr/125.webp)


### Check secure connections (HTTPS)


Whenever you submit personal, confidential or financial information to a website, whether it's a password, a credit card number or a simple registration form, it's important to ensure that the connection between your browser and the site is encrypted.


This is precisely the role of HTTPS (*HyperText Transfer Protocol Secure*). This protocol is based on TLS (*Transport Layer Security*) encryption, which enables :


- encrypt the data exchanged (no one can read or modify them in transit);
- verify the authenticity of the remote server via a digital certificate ;
- prevent man-in-the-middle (MITM) attacks, common on public or compromised networks.


In concrete terms, an HTTPS-enabled site is indicated by a closed padlock in your browser's address bar, usually at the top left of the Interface. Clicking on this padlock displays information about the site's TLS certificate (certification authority, validity date, etc.). The site address also systematically begins with `https://`.


![Browser address bar showing the closed padlock and an https:// address, the sign of an encrypted HTTPS connection](assets/fr/124.webp)


Conversely, if the site is still using HTTP (without the "S"), the connection is unencrypted. Any information entered can then be intercepted by a malicious actor located between you and the site: network operator, access provider, booby-trapped Wi-Fi hotspot, local malware, etc.


In theory, you should always check this information manually before entering data on a website. In practice, most modern browsers automatically flag HTTP sites as insecure. You can also activate an option to force the use of the HTTPS protocol in your browser's security settings, enabling you to block sites that don't support it.


In fact, very few sites today are accessible only via HTTP. This protocol is largely being abandoned in favor of HTTPS, not only for obvious security reasons, but also because it is penalized by search engines and flagged as potentially dangerous by modern browsers, which does not inspire trust among visitors.


### Choice of search engine


As we've already seen, it's important to distinguish between two elements that are often confused: the browser, which is an application installed on your computer (such as Firefox or Brave) and used to display web pages, and the search engine, which is an online service (such as Google) to which you submit queries to obtain results. These two elements are independent, although browsers often integrate a particular engine by default.


![Google Beta homepage from 1999, a search engine as a web service, distinct from the browser that displays it](assets/fr/122.webp)


The search engine you use has a direct influence on your privacy. In fact, every search you do can be :


- associated with your IP address if you are not using Tor or a VPN ;
- linked to your login and password if you are connected to an account ;
- stored and analyzed to create a behavioral profile;
- used for targeted advertising or resale to third parties.


So an engine like Google provides fast, relevant results (although [some studies suggest](https://consumerwatchdog.org/in-the-news/Wallet-hub-google-quality-issues-part-of-an-intentional-strategy/) that Google is becoming less and less effective), but at the cost of systematically monitoring your queries. Bing (Microsoft) and Yahoo follow a similar model of collecting your online activities to feed their advertising networks.


To limit this tracking, we recommend choosing privacy-respecting search engines that do not store any personal identifiers or your search history:


- [Startpage](https://www.startpage.com/);
- [Kagi Search](https://kagi.com/);
- [Qwant](https://www.qwant.com/);
- [Mojeek](https://www.mojeek.com/);
- [SearXNG](https://docs.searxng.org/) (which can be self-hosted).


![Startpage homepage with a search typed in the box, an example of a privacy-respecting search engine](assets/fr/123.webp)


In most browsers, you can manually configure the default search engine in the settings. This lets you avoid Google without changing your browser.


The best practices presented in this chapter form the basis for more secure, sovereign browsing. If you adopt them regularly, you will significantly reduce your exposure to threats.


Now that we've looked at the use of browsers and computers, in the next section we'll explore how to regain control of our cell phone.





# Taking back control of your phone

<partId>5f0ef9ad-5701-4620-89bf-eb6937adccac</partId>

## Mobile operating systems: Understanding the issues

<chapterId>020329e9-a2cb-464b-bb4c-ee4f0e5346c6</chapterId>

So far, we've focused mainly on securing and using your computer. However, for the majority of people, the smartphone is now the most used digital device in daily life.

Unlike computers, mobile phones generally operate on closed systems, that are tightly controlled by their manufacturers. Therefore, in this section, I propose that we explore the specific challenges related to mobile operating systems.

### Android: From open-source to Google control

#### A brief history of Android

Android now dominates the global smartphone market, with around 72% of devices in circulation. Its development began in 2003 with the creation of Android Inc. by Andy Rubin, Rich Miner, Nick Sears and Chris White. Their original goal was to design an operating system for digital cameras.

After several rejections from investors, Android Inc. decided to reorient its project towards the creation of a mobile operating system. To set the scene, in 2003-2004, the cell phone market was booming, largely dominated by manufacturers such as Nokia, Motorola, Sony Ericsson and Samsung. The majority of devices were "nature phones", equipped with physical keyboards, small color screens, and sometimes a basic camera. Smartphones already existed, but were mainly aimed at professionals, and carried by brands such as BlackBerry.

Google bought Android Inc. in 2005 for around $50 million. Between 2005 and 2007, the company developed its operating system internally, without making a public version. During this period, there were rumors that Google was preparing a mobile device, possibly taking inspiration from the BlackBerry, which was then rapidly gaining popularity.

But in January 2007, an event marked a major turning point in the history of the smartphone: Steve Jobs unveiled the first-generation iPhone. The general belief that a physical keyboard was indispensable was shattered. The iPhone introduced a device designed for fully touch based use, that single-handedly redefined market expectations.

Faced with this revolution, Google was forced to completely rethink the direction of its Android project in order to make it compatible with a touch-sensitive interface. Later in 2007, Google officially announced Android as an open-source project (the code was published in 2008) based on a modified Linux kernel, under the name *Android open-source Project (AOSP)*.

The first Android-powered device to reach the market, the HTC Dream, was released in 2008. It offered an environment that was still rudimentary, but entirely open: manufacturers and operators could freely adapt the system to their needs, while developers were able to create and distribute applications without prior validation. This approach quickly won over an active community and contributed to the widespread adoption of Android by many manufacturers.

![HTC Dream, the first Android phone (2008), with its slide-out physical keyboard and an early Android home screen](assets/fr/131.webp "Source : By Akela NDE - Own work, CC BY-SA 3.0")

However, this initial openness will gradually be limited by Google. Alongside the AOSP open-source code, the company is developing a suite of proprietary applications and APIs, grouped together under the name *Google Mobile Services (GMS)*. These will progressively include the Play Store, Google Maps, YouTube, Google Play Services, Gmail, Chrome and Voice Assistant. To be able to pre-install the Play Store, manufacturers must now sign a licensing agreement with Google and guarantee their devices' compatibility with GMS standards, which severely restricts their scope for customization.

Android experienced a rapid rise: it overtook iOS in market share as early as July 2011, and became the dominant mobile operating system in June 2012, following the sudden collapse of SymbianOS after Nokia abandoned it in favor of Windows Phone. Android has since remained the undisputed leader of the mobile market, and today forms a duopoly with iOS.

![Pie chart of the smartphone market: Android 72.2%, iOS 27.4%, others 0.4%, a duopoly](assets/fr/130.webp)

#### Open-source vs. Google

The Android project is based on a structural duality. On the one hand, the AOSP (*Android open-source Project*) represents the system's open-source base: it includes the Linux kernel, the system software stack, a minimal interface graphics and a set of APIs. This base is published under the Apache 2.0 license, and remains accessible to all. On the other hand, the environment actually used by the majority of Android users relies almost entirely on proprietary components developed by Google: *Google Mobile Services* (GMS).

These components are not open-source: they can neither be freely audited by the community, nor easily replaced. In order to legally pre-install them on their devices, manufacturers must sign licensing agreements with Google and submit to strict technical and commercial requirements. These requirements include: 

- mandatory integration of several Google applications as uninstallable system applications
- visual highlighting of certain applications (Google Search, Play Store, Gemini, etc.) on the home screen
- exclusive use of Google APIs for important functions such as synchronization, push notifications and geolocation

![Android logo: the Android wordmark next to the green robot head](assets/fr/132.webp)

This is gradually creating a structural dependency for smartphone manufacturers, and making the transmission of personal data to Google's servers almost inevitable for the end user. These services aim to guarantee a smooth, consistent user experience, but also centralize sensitive functions such as automatic data backup, passive geolocation, or permanent authentication via a Google account (often required to fully exploit one's device).

Although Android remains, in theory, an open-source system at its core, the majority of Android smartphones sold worldwide run on a version modified and enhanced by Google. In this version, the open-source layer is largely hidden beneath a proprietary, locked-down and intrusive overlay.

To really regain control, it's therefore necessary to turn to alternatives such as free ROMs (GrapheneOS, CalyxOS, etc.), which we'll look at later in this course.

### iOS: high security, but a closed system

#### A brief history of iOS

iOS is the operating system developed by Apple for its smartphones, introduced with the first iPhone in 2007 (then called "*iPhone OS*"). From the outset, Apple has adopted a strategy of complete vertical integration: hardware, software, operating system, online services and application store are all designed, controlled and maintained by Apple. Initially, native applications not produced by Apple were not even supported. This approach contrasts sharply with Android, whose ecosystem was much more fragmented from the start, and still is today.

![Steve Jobs holding up the first-generation iPhone at its unveiling in January 2007](assets/fr/133.webp)

iOS was initially based on the operating system used by the Mac: OS X. It uses a hybrid kernel derived from Darwin, itself derived from BSD Unix and the Mach microkernel. This technical foundation enables iOS to inherit a number of robustness and stability properties specific to Unix systems. The system is therefore designed around strict security principles, including:

- complete sandboxing of applications, preventing one app from accessing another's data or processes
- mandatory signature of application code, guaranteeing the integrity of binaries and their origin (App Store only)
- hardware data encryption right on the chip, via the *Secure Enclave*, a cryptographic coprocessor isolated from the rest of the system
- rapid security updates, deployed directly by Apple on all devices, with no intermediaries

This closed architecture enables Apple to guarantee a fluid and secure user experience. Centralized development also facilitates hardware-software optimization, with little variability between models, unlike Android. iOS is thus considered one of the most secure systems against computer attacks.

#### Disadvantages of closing iOS

However, this security relies on a strict lockdown of the end-user, who has virtually no technical control over his or her device. It is impossible to install applications other than via the App Store, except by means of a *jailbreak*, a complex, risky and often unstable operation that voids the warranty and compromises system security. This principle also underpins Apple's business model, which charges a commission on transactions carried out in third-party applications.

Customization is also very limited. It's not possible to profoundly modify system behavior, freely change the runtime environment, or directly access system files. So, in practice, the smartphone remains Apple's property, even after purchase, since you don't have full control over it.

![iOS logo next to an iPhone home screen with Apple’s widgets and apps](assets/fr/134.webp)

What's more, the mandatory integration of iCloud into the majority of services (backups, messaging, photos, location, Siri...) exposes users to a massive centralization of their personal data. Although Apple claims to have a privacy-focused model (and, unlike Google, its business model is not based on the exploitation of personal data), several limitations remain:

- some elements (such as connection metadata, Siri requests or error logs) still pass through Apple servers
- behavioral analysis mechanisms for contextual suggestions, App Store updates or message filtering use non-auditable proprietary models
- using services like iCloud implies implicit trust in Apple's infrastructure, with no control over where or how long data is stored

Finally, in terms of digital sovereignty, iOS represents a closed environment: no external authority (neither user nor independent organization) can verify or modify its operation. Users are therefore forced to trust Apple at every level: hardware, software, network...

### open-source alternatives with Android

As we've just seen, the standard Android ecosystem, dominated by Google, is based on an open-source version of the system (AOSP) with proprietary components (GMS). Several open-source projects are taking advantage of AOSP to offer alternative operating systems that are more respectful of privacy, without intrusive overlays, and with better user control. These alternatives are installed to replace the original system, in the form of customized ROMs. They allow you to regain control over the software, but also require minimal hardware control, as they are compatible with only a few devices.

#### Hardware requirements and warnings

Before installing, it's important to check your smartphone's compatibility with the chosen ROM. Most of these projects support a restricted list of models. Most of the time, you'll need to use the Google Pixel phones, because of their unlockable bootloader support and public drivers.

Installation requires unlocking the bootloader, an operation which allows a new system image to be written, but which completely erases the contents of the original device. Additional services, such as F-Droid or Aurora Store for apps, will also have to be installed manually.

Some manufacturers prohibit or complicate this operation, or even deactivate certain functions (camera, sensors, etc.) when changing systems. So it's important to choose a compatible phone (often a Google Pixel).

![Google Pixel phone seen from the front, back and side, the usual choice for installing an alternative Android ROM](assets/fr/135.webp)

#### GrapheneOS

[GrapheneOS](https://grapheneos.org/) is an enhanced AOSP ROM, designed to offer a higher level of security than standard Android. It is developed by an independent team and audited by experts. Graphene implements advanced security mechanisms, including:

- drastic reduction of the attack surface: default disabling of many functions (NFC, Bluetooth, etc.), locking of USB ports when the device is inactive, advanced control of pogo pins, etc.
- a stronger Android sandbox
- advanced memory protection
- granular permission control
- hardware encryption independent of Google
- etc.

![GrapheneOS home screen on a Pixel: a bare, minimal set of apps, with no Google services preinstalled](assets/fr/136.webp)

GrapheneOS integrates no proprietary components. You are free to add Google services or not, but these are strictly isolated (sandboxed in dedicated profiles). This makes the system extremely resistant to local attacks and the exploitation of system vulnerabilities.

Graphene is only compatible with recent Google Pixels (Pixel 6, 7, 8 and 9).

https://planb.academy/tutorials/computer-security/operating-system/grapheneos-08d43d7a-0b22-4638-a151-578d48d32d88

#### CalyxOS

[CalyxOS](https://calyxos.org/) is an intermediate system that aims to reconcile privacy, security and compatibility with everyday use. It is also based on AOSP, with security enhancements. Its special feature is the optional integration of MicroG, a free reimplementation of Google services. This makes it possible to run most Android applications dependent on Google services, without having to go through official proprietary binaries.

CalyxOS also offers pre-installed applications (Signal, F-Droid, Aurora Store, integrated VPN...), and a neat interface. It's easy to install via a graphical tool for Pixel users. Calyx is mainly compatible with Google Pixels, but also some Fairphone and Motorola models.

![CalyxOS logo: an eye-shaped emblem with a raised hand, next to the CALYXOS wordmark](assets/fr/137.webp)

#### LineageOS

[LineageOS](https://lineageos.org/), successor to CyanogenMod, is the most widely compatible alternative ROM. It supports several hundred models, thanks to a large community of contributors. Based on AOSP, it emphasizes customization, simplicity and freedom of use.

LineageOS gives you an Android system with no manufacturer overlays, no bloatware, full permissions management, easy updating and a streamlined interface. You can add Google services or opt for 100% free use.

On the security front, however, LineageOS does not integrate certain hardware protections or memory reinforcements found in GrapheneOS and CalyxOS. Its update system also depends on the community, which can introduce delays in security patches.

![LineageOS lock screen on a phone, with a teal theme and the time in the centre](assets/fr/138.webp)

### Which smartphone OS for which use?

When choosing your smartphone operating system, you need to be aware of the trade-offs between security, privacy, ease of use and application compatibility. Each solution has specific technical features that will directly influence your day-to-day experience, your control capabilities, and your exposure to commercial surveillance or vulnerabilities.

Standard Android (with GMS) remains the most widespread solution today. It offers full compatibility with all Android applications, ease of use and immediate access to popular services (Play Store, Maps, Gmail...). However, this ease of use relies on a strong integration of Google's proprietary services, with systematic data collection: GPS position, browsing history, call metadata, advertising preferences... So it's a poor choice if you're concerned about your digital sovereignty or privacy.

Apple's iOS system boasts a high level of security. However, this security is accompanied by extreme closure of the environment: The user cannot install applications outside the App Store (except in marginal cases), cannot modify system behaviors, and is entirely dependent on Apple for management of hardware, cloud storage and synchronization. It's an efficient and robust environment, but one that sacrifices any form of personalization or independence.

GrapheneOS is aimed at the most demanding profiles in terms of security and confidentiality. Its level of security does, however, impose some constraints: few compatible devices (only recent Google Pixel models), no automatic integration of third-party application services, and the need to manually configure alternative tools for updates, the store or notifications. If privacy and security are your priorities, this is clearly the best choice.

CalyxOS offers an interesting balance. The user experience remains close to standard Android, but without Google's direct oversight. It supports a reasonable number of models (notably the Google Pixel), and can be installed without advanced technical knowledge. For users who want a high level of security without sacrificing software compatibility, CalyxOS is a practical, well-balanced solution.

Finally, LineageOS is an AOSP distribution for users who want flexibility and control. It is compatible with a large number of devices, even older ones, allows complete customization of the system, and offers a lightweight alternative to OEM overlays. However, it doesn't natively integrate the advanced security enhancements found in GrapheneOS or CalyxOS, and doesn't always benefit from regular updates for all models. LineageOS therefore requires a certain amount of user discipline to remain secure over time.

| System | Security | Privacy | Compatibility | Customization |
| ------ | -------- | ------- | ------------- | ------------- |
| Android | 🟡       | 🔴      | 🟢            | 🟢            |
| iOS     | 🟢       | 🟡      | 🟡            | 🔴            |
| GrapheneOS | 🟢       | 🟢              | 🟡            | 🟡               |
| CalyxOS    | 🟡       | 🟢              | 🟡            | 🟡               |
| LineageOS  | 🟡       | 🟡              | 🟢            | 🟢               |

Regardless of your choice of mobile operating system, in the next chapter we'll look at the best practices you can adopt to effectively secure your phone and maintain a healthy digital environment.

## Securing your smartphone for everyday use

<chapterId>37b9499e-32cf-42c3-8715-15c6884d2ec7</chapterId>

In the previous chapter, we analyzed the issues associated with smart-phone operating systems, and explored various alternatives for gaining greater control over your phone. But choosing a good operating system isn't enough: to ensure real security and confidentiality, it's important to adopt a few good practices in your day-to-day use.

In this chapter, we'll take a step-by-step look at some basic recommendations that apply regardless of your smartphone Operating System.

### Updates

I'm going to repeat myself here, but every update released by developers potentially includes important security patches. What's more, smartphones are exposed to numerous risks due to their huge attack surface: Via mobile networks, third-party applications, wireless communications (Wi-Fi, Bluetooth, NFC, etc.).

Not applying these updates means deliberately leaving open known vulnerabilities, publicly documented in databases such as CVE (*Common Vulnerabilities and Exposures*). These flaws are sometimes automatically exploited by tools available online, without even requiring advanced skills. This makes an out-of-date phone an ideal target, even for large-scale automated attacks.

![Android security bulletin table of high-severity CVEs, with their type and the AOSP versions patched](assets/fr/139.webp)

It is therefore essential to enable automatic updates in your system settings, and to manually check every week that your device has the latest security patches. On Android, this is usually done in `Settings > Security > System Update`, and on iOS in `Settings > General > Software Update`.

#### Update support

Not all smartphones are created equal when it comes to software support. Many entry-level and mid-range devices stop receiving critical updates after just two or three years, exposing you to increasingly serious risks.

However, some brands have very good software support, notably Google (7 years), Fairphone (5 to 7 years), Samsung (5 to 7 years) and Apple (5 to 7 years). This criterion is very important when buying a new phone: A durable device is first and foremost a maintained device.

#### Use reliable application stores

Mobile applications represent a major source of risk: It's through them that the majority of modern Android malware passes. Installing an application via an `.apk` file received from an unknown site, or from an uncertified store, means taking the risk of installing a program that is deliberately malicious, or modified to include spying or data-stealing functions.

Even on official stores like Google Play Store or Apple App Store, you need to remain vigilant. Despite filtering mechanisms, malicious applications regularly manage to sneak in. For example, "Sparrow wallet" applications can sometimes be seen on the Play Store, even though this software only exists on PCs: This is undoubtedly a fraudulent application.

Before installing, take the time to check a few things: permissions required, number of downloads, overall rating, date of last update and user reviews.

On Android, alternative open-source stores such as [F-Droid](https://f-droid.org/) offer a more ethical and often more secure solution: each application is compiled from free sources, and manually audited. For necessary proprietary applications, tools like [Aurora Store](https://auroraoss.com/) allow access to the Play Store without a Google account, which limits data collection.

![Get it on F-Droid badge, the open-source alternative app store for Android](assets/fr/140.webp)

In addition to the Operating System, the applications installed on your smartphone also need to be kept up to date. You can activate automatic updates via your app store settings, and get into the habit of running a manual check at least once a week.

On Android, if you install applications via `.apk` files, you'll need to manage updates manually. Indeed, these applications installed outside official channels have no automatic update mechanism. So you'll need to regularly check the versions released by developers on GitHub or on their official website.

### Manage application permissions

On a smartphone, any application can request direct access to sensitive resources: Microphone, camera, precise geographic position, address book, files, SMS, motion sensors, etc. Such access is not trivial: Technically, when permission is granted, the application can exploit it in the background, on a continuous or ad hoc basis, sometimes without visible notification. That's why it's important to apply the principle of least privilege: to give each application only those authorizations that are strictly essential to its minimal operation.

![Android App info screen for an app, with Permissions showing Camera and Storage, where access can be reviewed and revoked](assets/fr/141.webp)

For example, a flashlight application doesn't need access to your contacts or geolocation. A weather application can work with manual localization, without GPS access. A PDF reader doesn't need to use the microphone or SMS. If in doubt, always refuse by default, then re-evaluate if the application isn't working properly. On some systems, it is also possible to grant authorizations only temporarily: either for a single use, or only when the application is running. This prevents an application from exploiting certain permissions in the background without your knowledge.

Android and iOS now offer granular permission control. You can manage them by application or by permission type. Take the time, once a month for example, to check active permissions via your phone's settings.

Some systems also allow you to automatically revoke authorizations granted to an application after a certain period of non-use. This limits the risks if you forget to uninstall an application.

### Screen lock

The physical security of a smartphone begins with its lock screen. This is the first barrier between a potential attacker and access to your personal data. The most reliable means is still the PIN code or complex password.

On the other hand, unlocking methods such as graphical schemes are strongly discouraged. Such schemes leave visible traces on the screen, are easy to memorize for a third party observing your gesture, and are rarely sufficiently complex.

Biometric systems (facial recognition or fingerprinting) offer obvious convenience, but should be used with caution. In the event of physical constraint (theft, police pressure, etc.), the fingerprint or face can be used without your active consent. In some countries, the use of biometrics does not enjoy the same legal protection as the secrecy of a password.

On the other hand, biometric systems can be circumvented (or could be in the future) using techniques such as visual face reproduction or the recovery of latent fingerprints on a surface. Their reliability also depends heavily on the security level of your device: For example, Apple's Face ID facial recognition is far more rigorous than that of some entry-level smartphones.

To sum up, here is the ranking from the best smartphone locking system to the worst:

- Alphanumeric password
- PIN code
- Biometrics
- Graphic diagrams
- No locking

![Smartphone lock methods ranked: password and PIN code in green, face and fingerprint biometrics in yellow, unlock pattern and no lock in red](assets/fr/142.webp)

For sensitive devices, the best solution is a password combined with biometric deactivation, with manual unlocking only. This may seem restrictive, but it's the best way to ensure protection. Obviously, for a PIN code or alphanumeric password, the longer and more random the better. It must also be resistant to brute force attacks.

### Use and data compartmentalization

As we have seen in previous chapters, compartmentalization is an important practice for limiting the risks in the event of a compromise to one part of the system. By creating separate environments for your different activities, you prevent an attack or data leak in one area from contaminating your entire device. On Android, this strategy can be implemented through a number of built-in mechanisms.

#### Use a separate professional profile

The *Work Profile* is a feature native to Android (since Android 5.0), which allows you to create a separate software partition within the same smartphone. In practical terms, this profile functions as an isolated container: Applications, accounts and data stored in this space cannot interact with those in the personal profile. This separation prevents data leakage between the two spaces, and limits access rights for applications. This feature is often managed internally within companies, but there are also ways of using it personally to isolate applications.

![Android home screens with the Personal and Work tabs: the Work Profile keeps its own separate set of apps](assets/fr/143.webp)

The Shelter tool is an open-source application that exploits this *Work Profile* feature of the Android system to offer non-professional users a simple way of creating an isolated environment. Shelter can be used to install and run sensitive applications in a protected space, greatly reducing their exposure to other software installed on the phone.

![Shelter app icon next to an Android app drawer on the Work tab, with isolated apps and a Pause work apps button](assets/fr/144.webp)

#### Use several separate phones

To take the separation of uses even further, it is possible to opt for the use of several physical devices, each dedicated to a different type of activity (personal, professional or sensitive). This physical separation ensures complete isolation, much stricter than software segmentation, since each phone operates completely independently.

If one smartphone is compromised, the others remain intact. This physical partitioning also has the advantage of simplifying the management of access and permissions on each device, and reduces overall exposure to potential threats.

### Control your data flows

Your smartphone is in constant communication with the outside world, whether via Wi-Fi, Bluetooth, NFC, GPS or mobile networks. Each of these channels represents a potential attack surface. Understanding how they work and securing them is therefore important for limiting risks.

#### Public Wi-Fi

Public Wi-Fi networks, such as those in cafes, hotels or public transport, are rarely secure. Even when they do require a password, it is often shared between many users, and the encryption applied is sometimes easily bypassed. An attacker connected to the same network can intercept your packets, capture credentials or inject malicious content via Man-in-the-Middle attacks.

To protect yourself, simply avoid using these public networks, or use a VPN, which will create an encrypted tunnel between your device and a remote server. This tunnel encapsulates your data, making it extremely difficult to intercept or modify.

https://planb.academy/tutorials/computer-security/communication/ivpn-5a0cd5df-29f1-4382-a817-975a96646e68

https://planb.academy/tutorials/computer-security/communication/mullvad-968ec5f5-b3f0-4d23-a9e0-c07a3e85aaa8

https://planb.academy/tutorials/computer-security/communication/mozilla-vpn-f55903d4-aece-4d59-b193-2eb073e59b67

As for your home Wi-Fi network, we'll talk about that in the last part of the SCU 202 course.


#### Bluetooth, NFC and GPS

Bluetooth (wireless protocol for short-range communications), NFC (Near Field Communication) and GPS (satellite positioning) are enabled by default on many smartphones. These technologies can be used as a gateway for local attacks: Remote code execution, unauthorized access, location tracking, even interception of communications in the case of Bluetooth (BlueBorne vulnerabilities, for example).

To limit these risks, always disable these functions when you are not using them. This drastically reduces the attack surface and prevents any attempt at exploitation.

#### Mobile networks

Smartphones are in constant communication with the base stations of telephone operators. This communication can be hijacked by certain *IMSI Catchers*, which simulate base stations to intercept your mobile data. These attacks enable a third party to identify your device, track your movements and, in some cases, intercept calls and messages.

![StingRay II front panel, an IMSI catcher that poses as a cell tower to intercept mobile phones](assets/fr/145.webp)

Some applications, such as SnoopSnitch on Android, can detect suspicious behavior in your exchanges with the network. These tools analyze the metadata of mobile communications and can alert you to changes in radio configuration or abnormal behavior, making you more vigilant against interception attempts.

The best way to secure your communications is to use secure messaging applications, whether for calls or messages. These applications don't use the mobile network, and ensure that exchanges are properly encrypted. We'll look at this subject in more detail in the next chapter.

### Securing your mobile device

#### Mobile antivirus

The usefulness of antivirus software on smartphones is often overestimated, largely due to aggressive marketing campaigns. Real threats on mobiles, especially Android, are generally linked to the installation of malicious applications from unofficial sources. On a device that is regularly updated, carefully configured (particularly in terms of authorizations), and uses only official or verified sources, the risk of infection is very low.

Also, Android devices are already equipped by default with Google Play Protect, which acts as an antivirus. Third-party antivirus applications use the same interface scanner, which simply adds redundancy. In practice, then, mobile antivirus offers little added value, whether on Android or iOS.

What's more, these applications can induce a false sense of security in users, leading them to believe that they are totally protected against threats, when in fact they offer only reactive protection. They offer no protection against phishing, nor against excessive permissions granted to applications, even though most threats to smartphones come from precisely these vectors.

Their real usefulness is therefore very limited, and these applications are sometimes costly, needlessly consuming battery power and resources. It's better not to use them, and simply to adopt the best practices presented in this chapter.

### Check outgoing connections

There are also smartphone firewall apps, such as NetGuard or RethinkDNS, which act as a local firewall directly on your device. They use Android's VPN API to intercept all outgoing traffic, without requiring root access.

In practical terms, this means you can individually block Internet access for certain applications, thereby considerably reducing the risk of unwanted data collection or unauthorized communications.

NetGuard, for example, lets you manage Internet access on an application-by-application basis, for both Wi-Fi and mobile data. RethinkDNS also offers advanced features such as DNS filtering, ad blocking and DNS query inspection to detect potential leaks.

![NetGuard firewall app on Android: per-app list where Wi-Fi and mobile data access can be blocked one app at a time](assets/fr/146.webp)

### Secure backup and management in the event of loss

#### Encrypt your backups

Regular backup of your smartphone data is very important for your security. But this backup must be encrypted, to prevent your sensitive data from being accessed by anyone who gets their hands on your backup media. This applies equally to photos, documents and application data.

To achieve this, you should use encrypted local solutions, such as an external disk or an encrypted USB key (e.g. with Veracrypt). Failing that, self-hosted cloud solutions such as *Syncthing* or *Nextcloud* allow you to back up your data on a personal server, while retaining total control over access and confidentiality. Unlike commercial cloud services (Google Drive, iCloud...), these solutions considerably limit the exposure of your information to third parties.

https://planb.academy/tutorials/computer-security/data/veracrypt-d5ed4c83-7c1c-4181-95ea-963fdf2d83c5

#### Remote wiping

A lost or stolen smartphone can become a rich source of information for an attacker: Personal data, browsing histories, connected accounts, etc. It may therefore make sense to configure native functions for locating, locking and remote wiping your device.

On Android, you can use *Find My Device* from Google Settings. On iOS, *Find My iPhone* plays the same role, accessible from iCloud. These tools allow you to immediately lock access, ring the device to locate it, or as a last resort, completely wipe data remotely. There are also similar services managed by manufacturers' software overlays, such as Samsung's *SmartThings Find*.

![Apple Find My app on an iPhone, Devices tab: a map locating the user’s iPhone and iPad](assets/fr/147.webp)

However, these features present significant compromises: They centralize your sensitive information (geolocation, logins, remote access, etc.) on the servers of a private company, and require you to keep your location enabled.

If you choose to implement them anyway, test these features in advance to make sure they'll work properly for the day you actually need them.

Alternatively, if you prefer not to use these remote control services, I strongly recommend that you back up your phone's data regularly to avoid losing your information if your device is lost or stolen. To limit the risk of an attacker gaining access to your information, set a strong password for your phone lock and SIM card.

We've come to the end of this chapter on best practices for your smartphone. In the next chapter, I'll show you the most suitable solutions for communicating securely and confidentially from your device, whether it is for making calls, exchanging messages or managing your newsgroups.

## Communicating without being overheard

<chapterId>e60773c6-ee96-47b2-a9fa-08d1bdbd1108</chapterId>

In today's connected world, a significant proportion of our personal, professional and sensitive exchanges take place via electronic messaging. However, the confidentiality of these communications varies greatly depending on the protocols used.

In this chapter, we will attempt to understand the technical and practical issues involved in using digital communication tools, in order to choose and use those that provide real protection against eavesdropping and surveillance.

### Why don't SMS messages protect your exchanges?

SMS (*Short Message Service*) has historically been very popular for text exchanges, but it is based on an obsolete protocol dating back to the late 1980s. This protocol, integrated into GSM (*Global System for Mobile communications*) standards, provides no end-to-end encryption mechanism. In practice, every SMS sent is transmitted in clear text over mobile operator networks (sometimes encrypted only on interface radio, but never end-to-end). This means that message content can be intercepted at several levels:

- by the operator
- by a malicious actor intercepting mobile traffic (e.g. via IMSI Catchers)
- or by government agencies with legal or illegal access to network infrastructures

The fact that SMS messages are stored on operators' central servers, and the weakness of the authentication system (the telephone number as a unique identifier), make messages easily intercepted and vulnerable to attack. SMS is therefore totally unsuitable for transmitting information, whether in a personal, professional or critical context.

These limitations also apply to MMS (*Multimedia Messaging Service*), which is based on the same technical foundations, with the addition of multimedia content (photos, videos).

In recent years, some operators and manufacturers have introduced RCS (*Rich Communication Services*), a technical evolution of SMS. RCS enables the sending of enriched messages (images, videos, acknowledgements of receipt, etc.) and integrates transit encryption (TLS), but this remains dependent on operator servers and does not guarantee end-to-end encryption in all cases. What's more, the fragmentation of its implementation between operators and manufacturers (between Android and iOS, for example) limits its adoption and real reliability.

Since 2021, Google Messages has adopted the Signal protocol to guarantee end-to-end encryption, but this feature is only accessible if both parties are using Google Messages.

In March 2025, the GSM Association published *Universal Profile 3.0* (UP 3.0), which finally establishes an interoperability standard for end-to-end encryption (E2EE) in RCS. As a result, when an exchange takes place via a UP 3.0-compliant RCS client, the content becomes unreadable for both the operator and an IMSI-catcher. Google and Apple have announced their intention to support this technology (it remains to be seen whether this will be interoperable). However, if one of the devices is not RCS UP 3.0 compatible, or if there is no IP connectivity, communication automatically switches to conventional, unencrypted SMS, making interception trivial.

On the Apple side, iMessage (launched in 2011) offers native end-to-end encryption between Apple users, but this protocol remains closed and limited to the iOS/macOS ecosystem. When exchanging messages with users outside this ecosystem, the message reverts to the classic protocol, losing all confidentiality. Encryption can also be broken if you or your counterpart saves your messages in iCloud without the *Advanced Data Protection* option.

In short, neither conventional SMS, nor MMS, nor even standard RCS can be considered reliable, universal solutions for preserving the confidentiality of exchanges. Only the use of Google Messages, iMessage or the future RCS UP 3.0 protocol can guarantee satisfactory confidentiality, provided that both parties adopt the same encryption protocol. And this is precisely where the main pitfall of SMS in the broadest sense lies: This messaging application, pre-installed on the majority of phones, brings together radically different protocols, and if the other party only supports the SMS protocol, your message will be transmitted in the clear, without you necessarily realizing it. This is why, until a universal and robust end-to-end encryption standard is established, I strongly advise against using conventional messages, as you remain far too dependent on your counterpart's choice of protocol to guarantee your own security.

Instead of SMS, I'd advise you to use dedicated messaging applications that use robust, transparent end-to-end encryption, enabling truly secure and private communication.

### Secure messaging: what are the solutions?

Faced with the limitations of SMS, a number of modern applications have emerged, some with end-to-end encryption. Here's a comparative overview of the main applications available today, to help you identify those that best meet your security and confidentiality needs.

#### Signal

Signal is an instant messaging application designed from the outset to offer maximum confidentiality and security. It is based on the *Signal Protocol*, which ensures systematic end-to-end encryption for every message, voice or video call, as well as for file sharing. This protocol is reused by many other messaging services, such as WhatsApp, Facebook Messenger, Skype and Google Messages (in its RCS implementations).

![Signal website homepage, “Speak Freely”, with phones showing a group video call and an encrypted chat](assets/fr/148.webp)

Technically, every conversation inside Signal is protected by an asymmetrical and ephemeral encryption mechanism: Session keys are dynamically negotiated and destroyed after use, thus limiting the risk of compromise. The transparency of the application, whose code is entirely open-source on both the client and server sides, means that any security expert or researcher can check its integrity and compliance with the stated cryptographic standards.

However, Signal has a weak point when it comes to anonymity: the application requires a valid telephone number for user registration and identification. Although this number is not systematically visible to your contacts (it can be hidden under a pseudonym), this requirement introduces a dependency on the telephone infrastructure, and therefore a potential traceability loophole.

In short, Signal is a very good messaging solution, but unfortunately it requires a connection from a telephone number.

https://planb.academy/tutorials/computer-security/communication/signal-8dfb5572-6962-4f1c-bfa5-3192da4e9a4e

#### WhatsApp

WhatsApp, owned by Meta (formerly Facebook), also uses *Signal Protocol* for its end-to-end encryption. So, in theory, your WhatsApp conversations are effectively protected against interception. However, it's not necessarily the best in terms of real confidentiality: the application collects a huge amount of metadata (numbers, frequency of exchanges, approximate location, contacts...), which can be commercially exploited by Meta for advertising or analytical purposes.

Also, the encryption applied by WathsApp cannot be verified, as its source code is proprietary. That's why I don't recommend using WhatsApp in a context where the confidentiality and security of your exchanges are important.

#### Telegram

Telegram is a very popular messaging service thanks to its ergonomics and features (public channels, bots, large groups...). However, its security is much more limited by default: only "secret exchanges" benefit from end-to-end encryption. All other conversations (the majority of users' daily exchanges) are stored unencrypted on Telegram's servers.

![Telegram chat on Android with a message’s menu open: reactions, Reply, Copy, Forward, Pin, Edit and Delete](assets/fr/149.webp)

Telegram can therefore technically access the content of the majority of conversations that are not explicitly protected. Even if the company takes a firm stance towards government authorities, Telegram is not an optimal solution for confidential or sensitive exchanges, unless you explicitly use its "secret exchanges", which are far less practical on a day-to-day basis. For private conversations, prefer Signal or SimpleX, presented in this section.

https://planb.academy/tutorials/computer-security/communication/telegram-09ab3cf3-7625-4267-97a1-24e59a9e5943

#### Threema

Threema, launched in Switzerland in 2012, stands out from most other secure messaging services thanks to its privacy-by-design approach. Unlike Signal, WhatsApp or Telegram, no phone number is required to create an account. The user is assigned a unique random identifier, enabling completely anonymous registration with no direct link to a real identity.

![Threema website homepage, “Secure. Anonymous. Trusted by millions.”, with the app’s chat list on a phone](assets/fr/150.webp)

Technically, Threema offers end-to-end encryption on all communications: messages, calls, files, groups, and other functionalities. Since 2020, the source code for mobile applications has been open-source, enabling independent auditing. On the other hand, the server infrastructure remains proprietary, although it is located exclusively in Switzerland, a country whose legislation is favorable to the protection of personal data.

The application is compatible with Android and iOS, and also offers a secure interface web, as well as a native client for Windows, Linux and macOS. Initial activation, however, requires a smartphone.

Another important aspect of Threema is its business model: the application is not free but to be purchased (around €5.99). This choice avoids dependence on a model based on data collection or advertising. To preserve anonymity when purchasing, activation keys can be purchased in bitcoins or cash directly on the Threema Shop for Android.

I think this messaging solution is excellent, but its main drawback is that the source code for its servers remains proprietary.

https://planb.academy/tutorials/computer-security/communication/threema-24382d25-df7b-4e96-b332-6968f748df74

#### SimpleX Chat

SimpleX Chat, launched in 2021, completely eliminates the notion of a user ID: no telephone number, no public pseudonym, no visible public key. Each user is identified solely by links or ephemeral QR codes. This architecture makes correlation between users virtually impossible, guaranteeing a high level of confidentiality.

![SimpleX Chat website, “Privacy redefined: the first messenger without user IDs”, with a chat on a phone](assets/fr/151.webp)

Technically, messages are encrypted from end to end and pass through relay servers. These relays have no knowledge of the sender, recipient or their keys. Once a message has been transmitted, it is immediately deleted from the server. SimpleX adopts an unfederated, decentralized architecture: servers share no global directory, and each user can install his or her own relay. This contrasts with solutions such as Matrix, where federated servers keep track of exchanges.

The protocol is entirely open-source: clients, servers and protocols are publicly accessible and audited. SimpleX is available on Android, iOS, Linux, Windows and macOS, with encrypted, portable local storage, so profiles can be transferred without a central server. Each user can also manage several isolated profiles, each with its own settings, nickname and photo. This flexibility makes it possible to clearly separate private life, professional life and pseudonymity.

Contacts are added via temporary links or static addresses (permanent but revocable identifiers). You can also choose between ephemeral exchange or a more classic mode, with fine-grained controls on visibility and authorizations (for example, hiding your real name behind a random, unique pseudonym for each contact).

In terms of security and confidentiality, SimpleX goes further than most existing messaging systems, limiting metadata to a minimum and eliminating any dependence on a central directory or unique identifier. However, this architecture imposes a number of compromises in terms of user-friendliness: sometimes less intuitive ergonomics, the need for a slight initial learning curve, and dependence on the availability of relay servers.

https://planb.academy/tutorials/computer-security/communication/simplex-chat-7a1efa11-4d0a-49c4-92aa-e18bf22c22b9

#### Session

Session, launched in 2020 by the Oxen Privacy Tech Foundation, is a messaging app designed to offer enhanced privacy and resilience in the face of surveillance. Session requires no personal information on registration: no phone number, no e-mail, just a pair of locally generated cryptographic keys. This enables anonymous authentication.

![Session app on a phone: a one-to-one conversation after the message request has been accepted](assets/fr/152.webp)

Technically, Session implements end-to-end encryption for messages, files, audio and calls, as well as for groups (up to 100 members). Messages are routed via a decentralized network based on node servers inspired by Tor's onion architecture. This mechanism offers advanced protection against network surveillance, including by ISPs and state actors.

The Session client and server are open-source. The software is available on Android, iOS, Windows, macOS and Linux, with an option to synchronize between devices via the mnemonic phrase similar to that used in Bitcoin wallets. This phrase gives the user exclusive control over his or her data, but also imposes a significant responsibility in terms of backup.

https://planb.academy/tutorials/computer-security/communication/session-b0e3193c-2129-4f1b-9013-c211210724c3

#### Keet

Keet, launched in 2022 by Holepunch (a company backed by Tether and Bitfinex), stands out for its radically decentralized approach: All communications (messages, audio and video calls, file transfers, etc.) take place directly between users, without passing through any central server. This P2P architecture eliminates intermediaries and considerably enhances the system's confidentiality and resilience.

![Keet app on a phone: a group room where members joined and exchanged their first messages](assets/fr/153.webp)

Keet encrypts all communications end-to-end. Registration is completely anonymous: no telephone number, e-mail address or identifier is required. This ensures enhanced confidentiality from the moment the service is activated. Video calls are of the highest quality, and file transfers are unlimited in size, making it suitable for both professional and personal use.

On the other hand, although some components (cryptography and networking) are published as open-source on GitHub, Keet's interface client was not fully open at the time of writing SCU-202 (May 2025). However, Holepunch has announced its intention to publish the entire code in the future.

Keet is available on Android, iOS, Windows, macOS and Linux, and can be synchronized between devices using a mnemonic phrase.

https://planb.academy/tutorials/computer-security/communication/keet-efdb759d-5e94-4bbf-b28c-5fa8669c809b

#### Olvid

Olvid, launched in 2019, is a French encrypted messaging service. Its strong point: Registration without any personal data. Identification is based on a direct exchange of cryptographic keys between users.

![Olvid logo next to two phones showing conversations in the app, in light and dark themes](assets/fr/154.webp)

Technically, messages on Olvid are encrypted from end to end, using a proprietary protocol specifically designed to protect not only message content, but also metadata: No one, including the central server, can know who is communicating with whom, or when. This model significantly reduces the risks of espionage and surveillance.

However, the server infrastructure remains proprietary and centralized, hosted on AWS (*Amazon Web Services*). The client code has been open-source for several years, but the server code is not published, which limits the technical transparency of the system.

Olvid's security model is based on an important principle: The total absence of a trusted third party in the establishment of digital identities. Unlike most encrypted messaging systems, which rely on a centralized directory to manage user identities, Olvid does not depend on any centralized infrastructure to guarantee the integrity of communications. This architecture eliminates the risks associated with directory compromise.

Olvid does use a central message distribution server, but its role is strictly logistical: It handles the asynchronous transmission of encrypted messages. This server is not involved in any stage of the encryption process, and knows neither the real identity of users, nor the content or metadata of messages (with the exception of the recipient's public key, which is required for routing). It can therefore be considered hostile by default, without compromising overall security. Even if it were compromised, it would not allow any access to the content of communications. Olvid therefore assumes centralized message distribution (for reasons of efficiency and quality of service), while guaranteeing security independent of this infrastructure.

Olvid offers two versions:

- A free version, offering all functions except audio and video calls (receiving only) and multi-device synchronization
- A paid version at €4.99 per month unlocks all features

The application is certified by ANSSI (*Agence Nationale de la Sécurité des Systèmes d'Information*).

Olvid is compatible with Android, iOS, Windows, macOS and Linux. Its ergonomics remain simple and accessible. The application also features an encrypted backup system for keys and contacts, so you can restore an account on a new device.

https://planb.academy/tutorials/computer-security/communication/olvid-05038dc1-62c0-4a47-be4e-3d23c6155bfd

### Messaging applications to avoid

Popular messaging applications such as WhatsApp, WeChat, Facebook Messenger, Instagram Direct Message, Snapchat and LINE are widely used on a daily basis. However, from a technical point of view, these platforms do not meet modern security standards suitable for private communications.

Generally speaking, the two fundamental criteria to consider when choosing a messaging service are: Does it provide end-to-end encryption, and is its code open-source? Then there are other features that may be of interest, such as anonymous registration or the use of a decentralized network architecture, but these first two elements are the basics. Encryption guarantees the confidentiality of your exchanges, while opening up the source code allows you to check that the encryption has been implemented securely.

Using services that fail to meet these two prerequisites are tantamount to entirely delegating the protection of your exchanges to commercial players whose economic interests often depend on exploiting them.

Here's a summary table of the main existing messaging applications and their features, as it stands at the time of writing (May 2025):

| Application          | E2EE 1:1       | E2EE groups   | Anonymous registration | Client open-source license | Server open-source license | Decentralized server | Creation year |
| -------------------- | -------------- | -------------- | ------------------- | -------------------------- | --------------------------- | -------------------- | ------------- |
| WhatsApp             | ✅              | ✅              | ❌                   | ❌                          | ❌                           | ❌                    | 2009              |
| WeChat               | ❌              | ❌              | ❌                   | ❌                          | ❌                           | ❌                    | 2011              |
| Facebook Messenger   | ✅              | 🟡 (optionnel) | ❌                   | ❌                          | ❌                           | ❌                    | 2011              |
| Telegram             | 🟡 (optionnel) | ❌              | 🟡                  | ✅                          | ❌                           | ❌                    | 2013              |
| LINE                 | ✅              | ✅              | ❌                   | ❌                          | ❌                           | ❌                    | 2011              |
| Signal               | ✅              | ✅              | ❌                   | ✅                          | ✅                           | ❌                    | 2014              |
| Threema              | ✅              | ✅              | ✅                   | ✅                          | ❌                           | ❌                    | 2012              |
| Element (Matrix)     | ✅              | ✅              | ✅                   | ✅                          | ✅                           | 🟡 (federated)          | 2016              |
| Delta Chat           | ✅              | ✅              | ✅                   | ✅                          | N/A                         | 🟡 (via email)       | 2017              |
| Conversations (XMPP) | ✅              | ✅              | ✅                   | ✅                          | ✅                           | 🟡 (federated)          | 2014              |
| Session              | ✅              | ✅              | ✅                   | ✅                          | ✅                           | ✅                    | 2020              |
| SimpleX              | ✅              | ✅              | ✅                   | ✅                          | ✅                           | ✅                    | 2021              |
| Olvid                | ✅              | ✅              | ✅                   | ✅                          | ❌                           | 🟡(no directory)   | 2019              |
| Keet                 | ✅              | ✅              | ✅                   | ❌                          | N/A                         | ✅                    | 2022              |
| Jami                 | ✅              | ✅              | ✅                   | ✅                          | N/A                         | ✅                    | 2005              |
| Briar                | ✅              | ✅              | ✅                   | ✅                          | N/A                         | ✅                    | 2018              |
| Tox                  | ✅              | ✅              | ✅                   | ✅                          | N/A                         | ✅                    | 2013              |

*E2EE = End-to-end encryption*

The security of your electronic communications depends above all on choosing the right application and adopting best practices. Understanding the underlying security mechanisms, identifying the flaws in conventional solutions and choosing reliable alternatives are the essential foundations for communicating without being overheard.

So far, we've explored how to secure your smartphone and how to select a reliable messaging app. In the next chapter, I propose to extend this study to all the major families of mobile applications, in order to find privacy-friendly alternatives to your favorite apps. Whether it is email, file storage, mapping, video or music streaming, what open-source applications are available to you?

## open-source applications: the best alternatives

<chapterId>9c0e056c-45ce-407c-b4b6-f648bbc1f7d5</chapterId>

Beyond instant messaging applications, it's important to remember that other applications on your smartphone can exploit your data for commercial purposes. Fortunately, there are open-source alternatives that respect your privacy. That's what I'd like to introduce to you in this chapter.

I won't go back over the alternatives for browsers and instant messengers here, as we've already covered them in detail in previous chapters.

### Customer emails

Email remains an essential communication tool, but the most popular applications, such as Gmail or Outlook, pose a number of privacy issues. These services often analyze your messages, store metadata and participate in the creation of advertising profiles.

**Alternatives**:

- [FairEmail](https://email.faircode.eu/)

FairEmail is a comprehensive, security-oriented Android application. It supports all IMAP/SMTP providers, enables message encryption via OpenPGP, blocks remote images (used as trackers), and uses no third-party services. It gives you fine-grained control over connections, notifications and synchronization behavior.

![FairEmail app icon, a white envelope on a blue square: an open-source e-mail client for Android](assets/fr/155.webp)

- [K-9 Mail](https://k9mail.app)

K-9 Mail is an open-source Android mail client, recently integrated into Mozilla's Thunderbird ecosystem. It supports multiple accounts, PGP encryption via OpenKeychain, and works without an intermediate server.

![K-9 Mail app icon, a red envelope on a grey robot body: an open-source e-mail client for Android](assets/fr/156.webp)

- [Thunderbird Mobile](https://www.thunderbird.net/mobile/)

Thunderbird Mobile is the mobile version of the popular open-source e-mail client developed by the Mozilla Foundation. True to the project's philosophy, the application emphasizes confidentiality, code transparency and the absence of intrusive telemetry. Thunderbird Mobile is based on the K-9 Mail application, of which it is the official successor on Android. It features advanced management of IMAP and POP accounts, e-mail encryption (via OpenPGP), and a simple, efficient interface.

![Thunderbird app icon, a blue bird wrapped around a white envelope: Mozilla’s open-source e-mail client](assets/fr/157.webp)

https://planb.academy/tutorials/computer-security/communication/thunderbird-91d02325-0361-4641-b152-8975890284a8
- [Tuta](https://tuta.com/)

Tuta (formerly "*Tutanota*") offers a complete end-to-end encrypted email solution, but its mobile client only supports Tuta accounts. It does not work with other providers. interface is modern and uncluttered, and registration requires no personal data.

![Tuta logo, a dark red cube shape and the tuta wordmark: an end-to-end encrypted e-mail service](assets/fr/158.webp)

- [Proton Mail](https://proton.me/mail)

Proton Mail is a secure Swiss-based messaging service offering native end-to-end encryption between Proton users. The mobile application is open-source, ad-free and collects no personal data upon registration. Proton Mail only supports Proton accounts, but allows encrypted sending even to external addresses via a password.

![Proton Mail logo, a purple envelope and the Proton Mail wordmark: an end-to-end encrypted e-mail service](assets/fr/159.webp)

An email system is based on 2 distinct components: The email provider (such as Gmail, Tuta or Proton Mail), which handles receiving, sending and storing messages via servers; and the email client, which is the application used to view and write your emails (such as Gmail the application, Outlook, K-9 Mail or Thunderbird). The client can connect to different providers via standard protocols such as IMAP or SMTP.

It is therefore possible to use a privacy-friendly open-source client while initially maintaining an account with a more traditional provider. Some applications, such as Gmail, Proton Mail or Tuta, offer email clients that also act as a messaging provider, and thus offer a complete solution integrating both the interface reading and sending/receiving email service.

Here are a few suggestions, when you're choosing your email provider:

- [Proton Mail](https://proton.me/mail)
- [Tuta](https://tuta.com/)
- [Mailbox](https://mailbox.org/)
- [Disroot](https://disroot.org/)
- [Mailfence](https://mailfence.com/)

### Cartography and navigation

Most classic mapping applications, such as Google Maps, Waze or Citymapper, collect a great deal of personal data. They record your movements, searches and habits, and use them for commercial purposes.

**Alternatives**:

- [Organic Maps](https://organicmaps.app/)

Organic Maps is a free offline navigation application. It is based on data from [OpenStreetMap](https://www.openstreetmap.org), an open, collaborative database. You download the maps of the regions you're interested in, then navigate without a network.

It contains no advertising, tracking or data collection. The app is particularly suited to journeys on foot, by bike or car, with interface simple, fast and distraction-free.

![Organic Maps app icon, a white map pin with two leaves on a green square: offline maps without tracking](assets/fr/160.webp)

- [OsmAnd](https://osmand.net/)

OsmAnd (*OpenStreetMap Automated Navigation Directions*) is another comprehensive open-source mapping application. It offers offline GPS navigation, detailed maps (including trails, bike paths and landforms), and extensive customization.

You can activate different layers (pedestrian zones, public transport, etc.), define speed alerts or integrate specialized maps such as those for hiking or nautical routes.

The free version is already very rich, and the paid version allows you to unlock even more features and support the project.

![OsmAnd offline map of a mountain area with trails and contour lines, in light and dark themes](assets/fr/161.webp)

### Office automation and documents

Classic office tools such as Google Docs or Microsoft Office are very practical, but pose serious confidentiality problems. Documents are stored on their servers, analyzed, and sometimes used for marketing purposes or to train AI models.

**Alternatives**:

- [Collabora Office](https://www.collaboraoffice.com/)

Collabora Office is a mobile version of LibreOffice, designed for Android and iOS smartphones and tablets. It lets you create, edit and share office documents without ever leaving your device or personal cloud.

The application supports collaborative editing when connected to a Nextcloud instance with the Collabora Online extension. This makes it possible to reproduce a Google Docs-like experience, but by hosting your files yourself.

![Collabora Office logo, the mobile version of LibreOffice suggested instead of Google Docs or Microsoft Office](assets/fr/162.webp)

- [ONLYOFFICE](https://www.onlyoffice.com/)

ONLYOFFICE is an open-source office suite. It lets you open and edit Word, Excel and PowerPoint documents directly on your mobile, even locally. You can also connect it to various cloud services for automatic synchronization, such as Nextcloud.

![ONLYOFFICE logo, an open-source office suite for editing Word, Excel and PowerPoint files on a phone](assets/fr/163.webp)

### File manager and cloud

Services such as Google Drive or Dropbox store your files on remote servers belonging to private companies. Your data can then be scanned and used for advertising or statistical purposes. What's more, you need an Internet connection and a third-party account to access them.

**Alternatives**:

- [Nextcloud](https://nextcloud.com/)

Nextcloud is an open-source personal cloud solution that you can host yourself or use via a trusted provider. It lets you synchronize, share and edit your files from your smartphone, while retaining total control over their storage.

On Android, you can install the official Nextcloud mobile app to access your personal cloud from anywhere. You can also add functions such as photo management, office, calendar and messaging.

![Nextcloud logo, the self-hostable personal cloud suggested instead of Google Drive or Dropbox](assets/fr/164.webp)

- [Material Files](https://github.com/zhanghai/MaterialFiles)

Material Files is an open-source file manager that's light and uncluttered. It lets you browse, move, copy or delete files locally on your Android device.

The application contains no ads or trackers, and requires no abusive permissions. It's an interesting alternative to the Google-supplied file explorer, often integrated into other proprietary cloud services.

![Material Files app icon, a white folder on blue: a light open-source file manager for Android](assets/fr/165.webp)

### Calendar / Diary

Many people use applications like Google Calendar or Outlook Calendar to manage their appointments. Yet these services are connected to centralized online accounts that collect data on your habits, meeting locations and interactions.

**Alternatives**:

- [Etar](https://github.com/Etar-Group/Etar-Calendar)

Etar is a simple, efficient and completely open-source calendar. It can run locally, but also allows synchronization via CalDAV, a standard protocol for synchronizing calendars with privacy-friendly services (such as Nextcloud or EteSync).

![Etar calendar on Android showing the month view of March 2020 with events, an open-source calendar that syncs via CalDAV](assets/fr/166.webp)

- [Simple Calendar](https://simplemobiletools.com/simplecalendar/)

This application is part of the "*Simple Mobile Tools*" suite. It requires no account or network access, making it ideal for completely offline use. You can add events, set reminders and organize views by day, week or month. Like the rest of the suite, Simple Calendar is ad-free, tracker-free and 100% open-source.

![Simple Calendar month view in French with color-coded events by category, an offline calendar with no account](assets/fr/167.webp)

- [Tuta Calendar](https://tuta.com/calendar)

Tuta Calendar, developed by the team behind Tuta Mail, is a fully end-to-end encrypted calendar designed to keep your events confidential. It works on Android, iOS and via a web client. Even the titles, descriptions and metadata of your events are encrypted, ensuring that no third party, including Tuta, can access your data.

![Tuta Calendar logo, the end-to-end encrypted calendar from the team behind Tuta Mail](assets/fr/168.webp)

- [Proton Calendar](https://proton.me/calendar)

Proton Calendar also offers native end-to-end encryption for your events and their metadata. It is accessible on mobile (Android, iOS) and via a web client, with a clear and intuitive interface. The service enables the creation of multiple calendars, import/export of events and sharing options. The web client is open-source, but the mobile applications are not yet fully open-source.

![Proton Calendar logo, Proton’s end-to-end encrypted calendar](assets/fr/169.webp)

### Note-taking

Applications like Evernote, Google Keep or OneNote are used to capture ideas, organize tasks or save lists. However, they all rely on proprietary online services, which centralize your data on their servers and often analyze your content for commercial purposes.

**Alternatives**:

- [Quillpad](https://quillpad.github.io/)

Quillpad is a lightweight application designed specifically for Markdown note-taking. It lets you optionally encrypt your notes, organize your content by tags and colors, and add reminders. Everything works without an account or connection, and data remains stored on your device. They can also be saved encrypted on pCloud.

![Quillpad app icon, a green Q with a feather: a lightweight Markdown note-taking app](assets/fr/170.webp)

- [Joplin](https://joplinapp.org/)

Joplin is a more comprehensive solution, offering synchronization of encrypted notes via compatible services such as Nextcloud, Dropbox or WebDAV. You can manage simple or structured notes (in Markdown), classify your documents, and even import file attachments.

Its interface is a little more complex than QuillNote's, but it's still perfectly usable on mobile, and suitable for both personal and professional use.

![Joplin on a laptop and a phone showing the same note with checklists, a table and images, synced across devices](assets/fr/171.webp)

### Password manager

Many users let their browsers store their passwords via solutions such as Google Password Manager. While convenient, this type of centralized management doesn't offer user-controlled end-to-end encryption, and exposes your credentials to risk should your Google account be compromised. For a more secure and sovereign management of your passwords, several open-source alternatives are available.

**Alternatives**:

- [Bitwarden](https://bitwarden.com/)

Bitwarden is one of the most comprehensive open-source password managers available. It encrypts all your credentials locally, lets you generate strong passwords, and offers encrypted synchronization between devices.

You can use Bitwarden's servers, or self-host it if you like for total control. Its interface mobile is clear and fluid, with seamless integration into the Android or iOS system.

https://planb.academy/tutorials/computer-security/authentication/bitwarden-0532f569-fb00-4fad-acba-2fcb1bf05de9

- [KeePassDX](https://www.keepassdx.com/)

KeePass is a historical password manager based on encrypted local files. On mobile, KeePassDX is an excellent Android implementation, compatible with all KeePass databases. It works offline, without a cloud, making it a good solution for those who want to keep their data 100% local.

![KeePassDX app icon, a white key crossed by an orange bar on green: the Android client for KeePass databases](assets/fr/172.webp)

There's also [KeePassium](https://keepassium.com/) for iOS, a well-integrated application in the Apple ecosystem, compatible with the KeePass format and open-source. Another iOS alternative for a KeePass client is Strongbox, but this software has not been open-source for several years.

https://planb.academy/tutorials/computer-security/authentication/keepass-f8073bb7-5b4a-4664-9246-228e307be246

- [Proton Pass](https://proton.me/pass)

Launched by the Proton team (known for Proton Mail and Proton Drive, among others), Proton Pass combines ease of use, end-to-end encryption and privacy-friendly Swiss infrastructure. The mobile application is intuitive, lets you add secure notes, and supports auto-completion. It's an excellent alternative for those who want a turnkey solution, without worrying about technical management.

![Proton Pass logo, Proton’s end-to-end encrypted password manager](assets/fr/173.webp)

### VPN

VPNs (*Virtual Private Network*) enable you to encrypt your Internet traffic and route it through a remote intermediary server. This masks your IP address, secures your connections on public networks (airport Wi-Fi, cafes...) and protects you against certain forms of surveillance.

However, not all VPNs are created equal. Popular services like NordVPN or ExpressVPN work well, but their approach remains commercial, with a model based on user tracking for marketing optimization. They also require account creation and often collect more data than they let on.

**Alternatives**:

- [Mullvad VPN](https://mullvad.net/)

Mullvad is one of the best VPNs in terms of privacy protection. It requires no email or password: Your account is linked to a simple random number. Payment can be made in bitcoins or cash. The mobile client is open-source, easy to use and powerful. Mullvad keeps no logs, does not track its users, and regularly publishes independent security audits.

https://planb.academy/tutorials/computer-security/communication/mullvad-968ec5f5-b3f0-4d23-a9e0-c07a3e85aaa8

- [IVPN](https://www.ivpn.net/)

IVPN is another excellent privacy-focused alternative. It offers a simple and efficient mobile interface, no log collection, and allows anonymous registration. You can also pay in bitcoins. The application incorporates a firewall blocking all non-VPN traffic, which can be very useful on a smartphone. The clients are open-source.

https://planb.academy/tutorials/computer-security/communication/ivpn-5a0cd5df-29f1-4382-a817-975a96646e68

- [Proton VPN](https://protonvpn.com/)

Developed by the Proton team, this VPN offers a free, ad-free plan. Proton VPN is based in Switzerland, subject to strict privacy laws, and publishes regular audits. Its clients are also open-source.

![Proton VPN logo, the Swiss VPN with a free, ad-free plan and open-source clients](assets/fr/174.webp)

### 2FA authentication

Two-factor authentication (2FA) is an additional layer of security on top of your password. It often relies on a one-time code generated every 30 seconds by an authentication application. This code is based on a secret shared between your device and the online service, according to the TOTP (*Time-based One-Time Password*) protocol. The best-known application is Google Authenticator, but it's not open-source and makes you dependent on the Google ecosystem.

**Alternatives**:

- [Aegis Authenticator](https://getaegis.app/)

Aegis is a comprehensive open-source application. It encrypts your 2FA database with a password, offers exportable backups (also encrypted), and lets you sort your accounts by directory. The interface is clear, modern and easy to restore on a new device, as long as you have the backup file and associated password.

![Aegis Authenticator logo, a blue stylized A: an open-source 2FA app with an encrypted database](assets/fr/175.webp)

- [Ente Auth](https://ente.io/auth/)

Ente Auth is a modern, open-source, multi-platform solution with end-to-end encrypted backups. It enables you to synchronize your 2FA codes securely on mobile, desktop and web. You can also use it offline, without cloud backup or account creation.

https://planb.academy/tutorials/computer-security/authentication/ente-auth-1928e65a-3b43-40f3-9efd-457ee2d79bb9
Ente Auth offers many additional features: Organization by tags, customized icons for each service, notes, favorites, integrated search, secure team code sharing.

![Ente Auth banner: open-source 2FA authenticator with end-to-end encrypted backups, and the app listing TOTP codes by tag](assets/fr/176.webp)

- [Authy](https://www.authy.com/)

Authy offers 2FA synchronization across multiple devices, which can be handy, but the application is not open-source and requires a phone number for registration, so we no longer recommend it: prefer Aegis or Ente Auth, described above.

https://planb.academy/tutorials/computer-security/authentication/aegis-authenticator-22cc4d35-fb46-4e54-8833-bc4b411518bc

https://planb.academy/tutorials/computer-security/authentication/proton-authenticator-047ca2eb-a922-4e0e-8f75-1b89d23951ae
If you'd like to find out more about password managers, 2FA authentication and VPNs, I recommend you read the dedicated chapters in the SCU-101 course:

https://planb.academy/courses/99c46148-7080-4915-a7e0-9df0e145cd47

### Weather

Classic weather applications like AccuWeather or Météo France often collect personal data, including your precise location, usage habits and sometimes even device identifiers, for commercial or advertising purposes. These services also rely on centralized proprietary APIs, limiting your control over what data is displayed or transmitted.

**Alternatives**:

- [Geometric Weather](https://github.com/WangDaYeeeeee/GeometricWeather)

Geometric Weather offers detailed forecasts and customizable widgets, all without advertising or intrusive data collection. Its code is open-source. The application supports several weather providers.

![Geometric Weather logo next to a phone showing the current weather and daily forecast](assets/fr/177.webp)

- [Prognoza](https://github.com/davidtakac/prognoza)

Prognoza is a minimalist application that gets straight to the point: Displaying current weather and forecasts. It offers several widgets. Prognoza is ad-free, tracker-free and requires no unnecessary authorization.

![Prognoza weather app in dark mode: current temperature, rain and an hourly forecast on a minimalist screen](assets/fr/178.webp)

- [Forecastie](https://github.com/martykan/forecastie)

Simple weather application, based on OpenWeatherMap, open-source, configurable, with widgets.

![Forecastie weather app: current conditions for a city and the Tomorrow tab with 3-hourly forecasts from OpenWeatherMap](assets/fr/179.webp)

More generally, on weather applications, it's better to manually configure the locations you're interested in than to activate automatic geolocation.

### Streaming audio/video

Popular platforms like Spotify or YouTube offer a seamless user experience, but at the cost of a significant compromise on privacy. These services constantly collect behavioral data: Viewing or listening history, time spent, content preferences, device used. This information is often used for profiling or targeting purposes.

**Alternatives**:

- [LibreTube](https://libretube.dev/)

LibreTube is an Android application that lets you watch YouTube videos without Google tracking you. All requests are redirected via a Piped proxy server, which anonymizes access to videos. Its interface is modern, fast and ad-free. The application requires no Google account, and lets you anonymously subscribe to channels or create local playlists.

![LibreTube logo, an Android client to watch YouTube videos without Google tracking](assets/fr/180.webp)

- [NewPipe](https://newpipe.net/)

NewPipe is another alternative YouTube client. Lightweight, ad-free, tracker-free and entirely open-source, it lets you view, download or listen to videos from YouTube (and other platforms such as SoundCloud or PeerTube) in the background. No connection to Google is required. NewPipe works completely independently of the official YouTube application, and does not require any Google service to operate.

- [VLC Android](https://www.videolan.org/vlc/download-android.html)

The popular VLC media player is also available on Android. It supports a wide range of audio and video formats, and lets you play files locally or over a network, all without advertising or data collection. It's an excellent solution for managing your own multimedia library locally, without connection to a third-party service.

![VLC logo, the orange traffic cone of the open-source media player also available on Android](assets/fr/181.webp)

- [Funkwhale](https://funkwhale.audio/):

Funkwhale is a decentralized platform for sharing and listening to music, with compatible clients.

### Keyboard

Virtual keyboards such as Google's Gboard or Microsoft's SwiftKey are ubiquitous on smartphones. However, they pose major privacy risks: Every character typed can theoretically be recorded, analyzed or transmitted to remote servers. Even if these companies claim to anonymize data, collection is still possible.

**Alternatives**:

- [OpenBoard](https://github.com/dslul/openboard)

OpenBoard is a minimalist, open-source Android keyboard based on the AOSP (*Android open-source Project*) keyboard. It contains no proprietary components or trackers, and never communicates with remote servers. Autocorrection, predictive typing and a personal dictionary work locally only.

- [FlorisBoard](https://florisboard.org/)

FlorisBoard offers a more modern, modular approach. Also open-source, it integrates advanced functions such as gesture input, personalized key layout and multilingual management. All data processing is done locally, without connection to external servers. FlorisBoard is still under development, but is already fully usable on a daily basis for those who want a powerful keyboard without sacrificing their privacy.

![FlorisBoard open-source keyboard on Android in dark mode, with a QWERTY layout and toolbar](assets/fr/182.webp)

### Calculator

The Google Calculator application, while effective, is still a Google product and comes with the usual risks associated with data collection and dependence on a centralized ecosystem.

**Alternatives**:

- [OpenCalc](https://github.com/Darkempire78/OpenCalc)

OpenCalc is a fast and easy-to-use open-source calculator, perfectly suited to everyday needs. It collects no data and works entirely offline, without advertising or dependence on any external service.

![OpenCalc calculator on Android with scientific functions, an open-source offline calculator](assets/fr/183.webp)

### Application store

The Google Play Store is the default source of applications on the majority of Android smartphones. However, it is deeply integrated with Google services and involves systematic data collection, even during simple searches or updates.

**Alternatives**:

- [F-Cold](https://f-droid.org/)

F-Droid is an exclusively open-source application catalog. All available software is freely auditable and downloadable, without advertising, tracking or dependence on Google services. The F-Droid application itself requires no user account.

![Get it on F-Droid badge, the open-source app catalog suggested instead of the Google Play Store](assets/fr/184.webp)

- [Aurora Store](https://auroraoss.com/)

Aurora Store lets you access the Google Play Store catalog anonymously, without a Google account. It's a free client that interacts directly with Google's servers, while masking your identity via a generic account. It's a valuable solution for continuing to use certain necessary proprietary: Applications, while avoiding Google Play telemetry.

### News

The Google News application, while practical and personalized, relies on a systematic analysis of your interests, browsing history and reading habits to refine its recommendations. This involves extensive collection of personal data, often used for advertising purposes.

**Alternatives**:

- [News](https://github.com/bubelov/news)

The *News* application, developed by Bubelov, offers a radically different approach. It's a minimalist RSS reader, designed to consult news without trackers, advertising or opaque recommendation algorithms. You can manually select your sources (press, blogs, podcasts, independent media, etc.), guaranteeing a neutral, private reading experience. The design is uncluttered, feeds are updated automatically, and no data is passed on to third parties.

### Contact

Google Contacts, like many default applications on Android, permanently synchronizes your address books with Google's servers. This means that all your contacts' information (names, numbers, e-mails, sometimes postal addresses or photos) is stored online and associated with your account. This centralization facilitates backup and synchronization, but raises major privacy issues.

**Alternatives**:

- [Connect You](https://github.com/you-apps/ConnectYou)

Connect You is a lightweight, uncluttered open-source alternative, designed for those who want to manage their contacts locally, without data collection or forced synchronization with a third-party cloud. It offers an intuitive interface, makes it easy to sort, search and edit your entries, and can integrate with CalDAV services if you're using a self-hosted contact server (via Nextcloud, for example).

### Photo management

Google Photos is great for automatically saving images in the cloud, organizing them or finding them by facial recognition. But this simplicity conceals the systematic processing of your data: Every image is analyzed, indexed and cross-referenced with your other Google data. Your photos can become an additional source of information, exploited for commercial purposes.

**Alternatives**:

- [Simple Gallery](https://github.com/SimpleMobileTools/Simple-Gallery)

Simple Gallery is a minimalist open-source application that works entirely offline. It's part of the *Simple Mobile Tools* suite. It lets you manage, sort, view and edit your images without any data leaving your device. It also features retouching, password protection and a recycle garbage can to recover deleted items. No tracking, no forced synchronization: Your photos stay with you.

- [Aves](https://github.com/deckerst/aves)

Aves is an alternative with a more modern interface. It provides smooth album navigation and advanced organization (tags, filters, sorting, etc.). It requires no Internet connection to operate, and collects no user data.

![Aves gallery on Android: a photo collection sorted by month and filtered by tags, all on the device](assets/fr/185.webp)

- [Ente Photos](https://ente.io/)

Ente Photos is an open-source service (clients + servers) for automatic photo backup with end-to-end encryption. Your images are encrypted on the device before being sent, ensuring that even Ente servers can't access them. Ente also offers a self-hosted version for advanced users.

![Ente Photos banner, safe home for your photos with end-to-end encryption, beside the app showing a photo library](assets/fr/186.webp)

- [Stingle Photos](https://stingle.org/)

Stingle is both a photo gallery and a camera application, combined with an encrypted backup service. Like Ente, photos are protected by end-to-end encryption. You can use their cloud service (1 GB free) or self-host the Stingle server for total control. The interface is simple, with no ads or trackers.

![Stingle Photos logo, an encrypted photo gallery and camera app with an end-to-end encrypted backup](assets/fr/187.webp)

### PDF reader

**Alternatives**:

Adobe Acrobat Reader, widely used for reading or annotating PDF documents, comes with a number of online functions that can expose your data: Active telemetry, cloud synchronization and the collection of information on your files or reading habits.

- [MuPDF Viewer](https://f-droid.org/en/packages/com.artifex.mupdf.viewer.app/)

MuPDF Viewer is an ultra-light, fast and totally open-source PDF reader. It consumes very few resources. Although it doesn't offer advanced features like annotation or signing, it does its job perfectly: Displaying your documents, without spying.

- [MJ PDF Reader](https://gitlab.com/mudlej_android/mj_pdf_reader)

MJ PDF Reader is a simple, open-source application that lets you read PDF files without advertising or connection to an online account.

### Phone

Google's Phone application, installed by default on many Android smartphones, works efficiently but collects a significant amount of usage data.

**Alternatives**:

- [Koler](https://github.com/Chooloo/koler)

Koler is an open-source telephony application designed to be beautiful, easy to use and privacy-friendly. It offers a fluid and intuitive interface for managing your calls, without trackers or personal data analysis. However, it does not currently include advanced call filtering or integration with third-party services.

![Koler app icon, a white phone handset on red: an open-source phone app for Android](assets/fr/188.webp)

### Translation

Google Translate is the benchmark in automatic translation, but its use systematically involves sending all your queries to Google, with built-in tracking and possible collection of sensitive data (Translated texts, history, etc.).

**Alternatives**:

- [TranslateYou](https://github.com/you-apps/TranslateYou)

TranslateYou is an open-source translation application that respects the privacy of its users. It works like an interface for various translation engines (LibreTranslate, LingvaTranslate, Mozhi, DeepL, etc.), and lets you choose a service that doesn't exploit your data.

No ads, no trackers, and an easy-to-use interface make TranslateYou a practical alternative to Google Translate.

![TranslateYou on Android translating Hallo Welt! into hello world!, with the language detected automatically](assets/fr/189.webp)

### Product scanner

Yuka is widely used to scan food and cosmetics products and assess their quality, but it relies on an opaque model, with questionable rating criteria, a partially proprietary database and a non-open-source application. What's more, its operation requires connection to a centralized server, with potential collection of usage data.

**Alternatives**:

- [OpenFoodFacts](https://world.openfoodfacts.org/open-food-facts-mobile-app)

OpenFoodFacts is a much more transparent and privacy-friendly alternative. This collaborative open-source project offers a global database, fed by user contributions. Nutritional information, ingredients and labels can be accessed transparently, without abusive data collection.

The mobile application lets you scan barcodes, immediately access product data sheets, and contribute to the database yourself. It's completely free to use, with no advertising or trackers.

### Sharing nearby

Functions such as Quick Share (Android) or AirDrop (iOS/macOS) let you send files between nearby devices via Bluetooth and direct Wi-Fi, without an Internet connection. They are practical, but rely on closed systems, sometimes linked to Google, Samsung or Apple accounts.

Quick Share is now the standard on Android. This software, originally developed by Samsung, was unified in 2024 with Nearby Share by Google, resulting in a single application for file sharing on Android.

**Alternatives**:

- [Snapdrop](https://github.com/SnapDrop/snapdrop)

Snapdrop is a free, open-source alternative that requires no installation. It lets you share files between devices connected to the same local network, simply via a web browser. Transfer is direct (peer-to-peer) and data never passes through a remote server.

An interesting alternative is [PairDrop](https://github.com/schlagmichdoch/pairdrop) (a Fork of Snapdrop), which offers a few extra features.

- [Warpinator](https://github.com/linuxmint/warpinator)

Warpinator, developed by Linux Mint, makes it easy to transfer files between devices connected to the same Wi-Fi network. It works peer-to-peer, without cloud or third-party server, with a simple interface. Ports exist for Android, enabling files to be transferred between phone and computer.

- [LocalSend](https://localsend.org/)

LocalSend is another free, full-featured alternative with a neat interface. Entirely open-source, this application enables decentralized, end-to-end encrypted file transfers between devices connected to the same local network. No intermediate servers are used, ensuring that your data never leaves your home network.

![LocalSend banner: share files to nearby devices, free, open-source, cross-platform, with a phone receiving files](assets/fr/190.webp)

### Books

Applications such as Goodreads, although widely used, raise serious privacy issues. This platform is owned by Amazon, which collects a great deal of data on your reading, preferences, ratings and reviews. In addition, interface relies heavily on user tracking and behavioral analysis for commercial purposes.

**Alternatives**:

- [Openreads](https://github.com/mateusz-bak/openreads)

Openreads is the open-source alternative for privacy-friendly reading tracking. This application lets you create a personal digital library, track your reading progress, rate and comment on books, and access recommendations based on your own criteria, without centralized analysis or tracking. All data remains on your device or is synchronized via self-hosted services.

### Clock, alarms and timers

**Alternatives**:

- [Chrono](https://github.com/vicolo-dev/chrono)

Available on F-Droid and entirely open-source, Chrono offers a modern, uncluttered interface, with no advertising or data collection. It lets you create customizable alarms: Repetition according to specific days or date ranges, choice of sound, progressive intensity, vibrate, or even tasks to be carried out to deactivate the alarm (Solving a calculation, rereading a text, etc.).

The application also integrates a timer and stopwatch, with lap recording, statistics, time comparisons and multi-timer management. You can configure multiple time zones, customize the theme (colors, styles, animations), and even organize your alarms and timers with labels.

To explore the topic further, I recommend visiting the website [*Awesome Privacy*](https://awesome-privacy.xyz/), which lists the best privacy-friendly alternatives to the software you use daily.
___

⚠️ ***Caution**: Although the alternatives presented in this chapter are mostly open-source and privacy-oriented, they are not without their limitations or risks. Some may cease to be maintained, have unpatched vulnerabilities, become proprietary or even, potentially, be malware. Some may also be illegal in your local jurisdiction. I have written this chapter in June 2025, but the situation for these applications may have changed since then.*

Furthermore, I have not personally audited the code of all the tools mentioned, and my recommendations should in no way be seen as absolute guarantees. It is therefore important for everyone to do their own research before using these applications.

___

# Securing your local network

<partId>23e49e48-34c9-435c-a36f-1c86b0254275</partId>

## Better understand your home network

<chapterId>8a7577e0-4a27-4331-a6d9-7a4c838fa720</chapterId>

Digital security often starts with a good command of the home network. Your home network is the Internet's first point of entry into your personal environment, and it's the Internet that poses the biggest threat to both your security and your privacy.

Understanding how your local network works, how your data flows and which devices are responsible for managing these flows is vital to your digital sovereignty.

In this chapter, we'll gradually explore the basic concepts of home networking, from an explanation of what the Internet is to concrete details such as the allocation of local IP addresses and the role of the router. The aim is to go back over the theoretical basics that are essential for a proper understanding of the following chapter, which will deal with more practical aspects.

### Internet

#### A brief history of the Internet

The history of the Internet goes back to the late 1960s, in a context of scientific and military research. The initial project, dubbed "ARPANET", was launched by the American agency ARPA (now DARPA) to interconnect several research centers and enable the sharing of resources.

![ARPANET logical map from March 1977: the US research sites and their computers linked into one network](assets/fr/191.webp)

The aim was also to design a resilient network, capable of continuing to operate even if part of its [nodes](https://planb.academy/resources/glossary/node) were destroyed (a necessity in the midst of the Cold War). ARPANET enabled the first communications between remote computers in 1969.

![Map of ARPANET nodes across the United States, linked to Hawaii and Norway, with TIP and IMP nodes in the legend](assets/fr/192.webp)

Over the decades, the project expanded, notably with the standardization of the TCP/IP protocols in 1983, which became the common technical foundation of the entire Internet. In the 1990s, the advent of the *World Wide Web*, discussed in a previous chapter, made the Internet accessible to the general public by simplifying access to documents via browsers. This major turning point transformed the Internet into a universal communication and information tool.

#### What is the Internet?

The Internet, which literally means "interconnected network", is a global infrastructure that enables billions of devices to communicate with each other. It's not a single service, nor a specific location, but rather a collection of public and private computer networks, interconnected on a planetary scale. Each player (private individual, company, public authority, etc.) can connect its own network to the rest of the world, provided it complies with certain standardized technical protocols that enable devices to understand each other.

The Internet infrastructure is based mainly on two protocols:

- **IP** (*Internet Protocol*) Identifies each connected device and routes data packets.
- **TCP** (*Transmission Control Protocol*) Segments the flow, checks for errors and puts the segments back in order.

→ For real-time uses where reliability is less important than latency (VoIP, DNS, streaming, etc.), another transport protocol is often used instead of TCP: UDP (*User Datagram Protocol*).

These two protocols work together to ensure that messages sent from one point to another arrive complete and in the right order.

In concrete terms, when you visit a website, for example by typing an address into your browser, several operations are triggered in the background. First, your computer or smartphone must convert the readable address (such as `planb.network`) into an IP address, using a service called DNS (*Domain Name System*). Once the web server's IP address has been obtained, the data can be sent to its destination.

This data then follows a complex path. First, it passes through your home router and modem, before reaching your ISP's infrastructure. From there, it potentially crosses several intermediate networks (sometimes transoceanic cables, transit routers, Internet exchange points, etc.) before reaching its destination: The server of the site you wish to visit. This in turn sends the data (the site's content) in the opposite direction.

![Diagram of a request to planb.network going from the laptop through router, modem and ISP to the Plan ₿ Network server, and the page coming back](assets/fr/193.webp)

The Internet can therefore be summed up as an immense decentralized network, based on common rules, where each device can potentially communicate with another, wherever it may be in the world. But while this openness enables digital exchanges, it also requires you to adopt a vigilant posture: Every online action passes through infrastructures that you have no control over, and the confidentiality of your exchanges depends on how you configure and use these tools.

### The role of the modem and router

In most modern homes, Internet access is provided via a central device that acts as a modem and router. The name of this device varies from country to country (in France, it's called an "Internet Box"). It's this multi-functional device supplied by the ISP that connects you to the rest of the Internet network.

→ *ISP = Internet Service Provider.*

This device combines 2 main functions:

- **The modem role**

The modem (short for "*modulator-demodulator*") is the component that connects your ISP network to your home. It adapts the electrical or optical signals received (via fiber optics, coaxial cable, ADSL or the mobile network) into digital signals that can be understood by your devices. Conversely, it converts the data from your equipment into a format that can be transmitted over the operator's infrastructure. This step is essential if your home network is to communicate with the Internet.

- **The router role**

The router is the heart of your local network. It distributes the Internet connection to all your devices: Computers, smartphones, connected objects, printers, etc. It assigns each of them a local IP address (Distinct from your public IP visible on the Internet). The router then organizes incoming and outgoing traffic, ensuring that data reaches the right device. It can also integrate a firewall, filter network packets or manage port forwarding rules. NAT masks your local network from the eyes of the Internet, using a single public IP address to represent all your devices. Only the router knows which local device initiated which request.

In some countries, these two functions are sometimes split between two separate devices: A modem and a router.

In practice, a modern modem router often includes other complementary functions: A Wi-Fi access point, an Ethernet switch, an administration interface, and sometimes even a file server and other features.

Understanding the role of the router-modem is a key factor in securing your local network. In a way, this device forms the boundary between the outside world (the Internet) and your private digital environment. Incorrect configuration, weak passwords or obsolete firmware can turn this gateway into a gaping hole. Conversely, a well-configured modem-router becomes a bulwark against intrusions.

In the next chapter, we'll look at how to optimize this configuration, identify common weak points, and regain control of this device.

### The local area network (LAN)

The local network, or "LAN" (*Local Area Network*), refers to all the digital connections inside your home. It includes all devices connected to your router: Computers, smartphones, tablets, printers, etc.

Unlike the Internet, which is a global, public network, the local network is a private, partly isolated space designed to enable devices to communicate with each other, without their exchanges leaving your home. For example, when you send a file from your computer to a Wi-Fi-connected printer, or control a connected light bulb via your telephone, these communications take place exclusively locally, without passing through a remote server.

![Diagram of a LAN: computers linked to the router, which goes through the modem to reach the Internet](assets/fr/194.webp)

This is based on a set of standard technologies and protocols, the most important of which is the IP protocol. Each device on your local network is assigned a local IP address (usually in the format `192.168.x.x`), which serves to uniquely identify it within that network. This address is not visible from the Internet. Only your public IP address, shared by all devices via the modem, is exposed outside your home.

But this apparent isolation should not give you a false sense of security. A poorly configured local network can become a gateway for attacks, particularly in the following cases:

- If open services (such as file shares or administration interfaces) are accessible from the Internet
- If Wi-Fi is not secure (weak password or obsolete encryption system)
- If certain connected objects communicate with the outside world in cleartext or leave ports open

So it's important to understand your network's internal flows, and control which devices can interact, both with each other and with the outside world.

### Wi-Fi

Wi-Fi (short for "*Wireless Fidelity*") is a wireless communication technology that lets you connect your devices to your local network, without the need for a cable. This technology is based on the transmission of data via radio waves, generally in the 2.4 GHz and 5 GHz frequency bands (or even 6 GHz for Wi-Fi 6E and Wi-Fi 7 networks).

But this ease of use comes with its own risks. Unlike wired connections (such as Ethernet), Wi-Fi signals penetrate walls and can be picked up from dozens of meters away. This means that people outside your home (on the street, in a neighboring building, even from a vehicle parked nearby) can try to detect your network and connect to it if it's not properly secured.

![A house sending Wi-Fi waves out to a car parked outside: the signal can be picked up beyond your walls](assets/fr/195.webp)

An attacker with access to your Wi-Fi network could then:

- Intercept unencrypted data passing over the network (e.g. DNS requests or HTTP traffic)
- Access your files or devices if they are poorly protected
- Inject malicious content into your browser
- Use your Internet connection without your knowledge, or even carry out online attacks from your public IP address

To guard against these threats, you need to secure your Wi-Fi network. We'll look at how to do this in the next few chapters.

### Local IP addresses

When you connect a device to your home network, it receives a local IP address. This address is made up of four numbers separated by dots (e.g. `192.168.1.14`). It is used to uniquely identify each device within your local network. It's thanks to this address that your router knows which device to send data to (for example, a web page or video you've requested).

It's important to understand that these local IP addresses are not visible from the Internet. They belong to reserved ranges, defined by international standards, which cannot be used on the public network. The three most common local IP address ranges are:

- `192.168.0.0` to `192.168.255.255` (generally for private users)
- `10.0.0.0` to `10.255.255.255` (generally for companies)
- `172.16.0.0` to `172.31.255.255`

The same device can therefore have an IP address like `192.168.1.42` at home, while another user in another country will have another device with the same IP address on his own local network, without there ever being any conflict, because these addresses don't leave the home network. It's the router that provides the link between your home network and the public Internet, translating these addresses via a mechanism called "NAT" (*Network Address Translation*).

Local IP addresses are generally assigned dynamically, using DHCP (*Dynamic Host Configuration Protocol*). When you connect a new device to the network, it sends a DHCP request for an address, and the router assigns it an available free address within the defined range. This address may vary over time.

It is, however, possible to configure fixed IP addresses for certain devices. This means reserving a specific address for a given device, on a permanent basis. This is useful in a number of cases, for example:

- For easy access to a personal server or NAS from another device
- To print remotely to a network printer without having to search for its address
- To create filtering or port forwarding rules in your router

### Network ports

To understand how a local network works, you need to know that each IP address (whether local or public) is associated with a series of numerical ports, numbered from `0` to `65535`. These ports are not physical: They are virtual entry or exit points that enable applications and services to communicate across the network.

Every time a device communicates via the Internet or a local network, it does so by combining an IP address and a port number. This makes it possible to identify not only which device to send data to, but also which specific application or service on that device. For example:

- Port `80` is used to access HTTP web pages
- Port `443` is used to access HTTPS web pages (encrypted connection)
- Port `22` is used for SSH connections
- Ports `25`, `465` and `587` are used for sending e-mails (SMTP)
- Port `110` is used to retrieve e-mails via the POP3 protocol
- Port `143` is used to retrieve e-mails via the IMAP protocol
- Port `21` is used for file transfers via the FTP protocol
- Port `53` is used for DNS queries...

These ports are also used in systems such as Bitcoin or Tor, where specific ports are used by default for peer-to-peer communications or traffic routing:

- Port `8333` is used for P2P connections on Bitcoin Mainnet
- The `18333` port is used for P2P connections on Bitcoin Testnet
- Port `8332` is used for the interface RPC of a Bitcoin node
- Port `9050` is used by Tor's SOCKS5 proxy
- Port `9150` is used by the Tor Browser

In other words, a port is like a dedicated door. When you visit a web site, your computer opens a source port and sends a request to the remote site's IP address, targeting port `443` if it's an encrypted connection. The remote server then returns the response via the same channel. On a router, this notion of port is important: It needs to know which device and which local port to redirect incoming data packets to.

But this ability to open ports also introduces a security risk. A port left open unnecessarily can be detected by network scanning tools and exploited by attackers if it is associated with a vulnerable or misconfigured service. It's like leaving a door open. But more on that later.

Understanding the basic operation of your home network is therefore very important. A good grasp of the basics of your modem, Wi-Fi, routers, local IP addresses and ports enables you to identify potential risks and act accordingly to strengthen your digital security.

In this chapter, we've covered the important concepts of home networking. In the next chapter, we'll look at how to secure your local Internet infrastructure in practice, and how to configure your Wi-Fi correctly to optimize your security.

## Secure your home network in just a few steps

<chapterId>d5577b2e-5247-4d10-8685-4906391e2cc1</chapterId>

As we discovered in the previous chapter, securing your home network is very important to protect your privacy, your personal data, and to guarantee your digital sovereignty.

After reviewing the theoretical basics, this chapter will guide you through clear, practical and effective steps to enhance the security of your local network.

*Please note: The information provided here is general, as Plan ₿ Academy is aimed at an international audience. Depending on your local circumstances and your ISP, certain best practices may not be mentioned here, or may apply in a different way.*

### Choosing and securing your network equipment

The security of your home network starts with the right choice of hardware: the router, or in some cases a modem router. This device provides the link between your local network and the Internet. It therefore plays a central role in protecting your data.

It's important to choose modern equipment, maintained by its manufacturer, and compliant with recent security standards. Today (June 2025), it is recommended to opt for a device compatible with the WPA3 (*Wi-Fi Protected Access 3*) encryption protocol, which succeeds WPA2 and corrects several of its flaws. In particular, WPA3 improves resistance to brute-force attacks on Wi-Fi passwords, and introduces better isolation between network clients.

A Wi-Fi 6, Wi-Fi 6E or Wi-Fi 7-compatible router will give you improved speeds and, above all, native support for modern security technologies. Conversely, very old equipment, especially that no longer receives software updates, may contain known, unpatched vulnerabilities. They therefore represent a risk for your entire network, even if you configure them correctly. Compared with cell phones or computers, routers are equipment that we tend to keep for many years. However, it may be a good idea to replace them more regularly, in order to benefit from a more modern, more secure model.

**Attention**: As a general rule of thumb, the routers provided by ISPs may lack the essential update feature, as well as personalization capabilities. In some cases, ISPs may also have unrestricted access to the end user's internal network.

So make sure you systematically update your router's firmware. These updates correct vulnerabilities, add new features and enhance overall system stability. Some manufacturers offer automatic updates, but in some cases you'll need to check manually via your router's interface administration tool. As with your phone, computer, operating system and software, it's important to update your router regularly. You can make this part of your weekly routine - Every Sunday, for example - by drawing up a list of all the items you need to check and keep up to date.

Alternatively, you may enable auto-updates or at least auto-scan for new firmware updates if you prefer to act manually. While the auto-update feature may still pose a security threat, failing to update the router's firmware regularly will expose your local network to publicly known vulnerabilities.

**Example**: When purchasing your own router, it may be a good idea to look for established firms in the industry that have been providing routers on the market for a long time. For instance, Fritz!Box routers have a longstanding reputation as plug-and-play devices, well-suited for use in both family settings and small-sized companies. Their software update policy typically extends over several years.

If your router is no longer maintained but still works correctly from a hardware point of view, you may be able to install an alternative open-source firmware, such as:

- OpenWrt, a Linux distribution specializing in routers, offering great flexibility and regular updates
- pfSense and OPNsense, two FreeBSD-based (Unix-like) systems for x86 firewalls and routers

**Note**: Some ISPs supply their customers with bulk routers made by a single company that simultaneously provides many different ISPs around the world. You may find that in order to install one of the alternative firmwares on the router, someone else may have already discovered how to do it, even if they are on the other side of the world.

![OpenWrt logo and the OpenWrt 18.06.1 terminal banner, the open-source firmware for routers](assets/fr/196.webp)


https://planb.academy/tutorials/computer-security/operating-system/opnsense-90c2785d-a0d7-4981-be8d-d290bbeb8263

https://planb.academy/tutorials/computer-security/operating-system/pfsense-24eea96a-2fdc-42a6-a77b-89bc29149864

These systems enable finer control of firewall rules, outgoing and incoming connections, network segmentation (VLANs) and DNS management, but are aimed more at advanced users.

**To sum up, I recommend to**:

- Choose a recent router
- Keep your system up to date
- Consider alternative firmware if necessary

### Change default logins and passwords

One of the most common (and dangerous) mistakes is to keep the default credentials provided by the router manufacturer, or to use a weak password.

Historically, default router credentials were highly insecure and often identical for all users, such as the well-known `admin/admin`. These basic credentials were public, documented in user manuals and widely recorded in databases used by attackers. In this case, anyone detecting the presence of your router could attempt unauthorized access simply by testing these known combinations.

Today, most manufacturers assign a unique, robust password to each router. However, even in this case, I recommend changing the default credentials. This reduces supply chain risks, and prevents the original password (sometimes printed on the router label) from compromising your security.

It is therefore imperative that you change your identifiers immediately after installing your router:

- The username (if available) of the administration interface
- And above all, the administration password, which protects access to all network configuration, as well as the Wi-Fi password

This password must be long (40 characters), complex (numbers, lowercase, uppercase and symbols), unique (not to be reused elsewhere), and random. I obviously recommend using a password manager to generate and store these credentials securely.

https://planb.academy/tutorials/computer-security/authentication/bitwarden-0532f569-fb00-4fad-acba-2fcb1bf05de9

https://planb.academy/tutorials/computer-security/authentication/keepass-f8073bb7-5b4a-4664-9246-228e307be246

Warning: don't confuse the router's administration password (which protects access to its configuration) with the Wi-Fi password (which allows you to connect to the wireless network). These are two different elements, and both need to be changed.

Finally, some modern routers feature two management interfaces: A local interface web (accessible via an address such as `192.168.1.1`) and a cloud interface (enabling remote management via the Internet). If the latter is enabled by default, I advise you to disable it if you're not using it, or reinforce its security with a strong password and possibly two-factor authentication (2FA) if available.

### Secure router configuration

The router is the heart of your home network. Its configuration plays an important role in the security of all connected devices. Unfortunately, many of the functions activated by default on these devices can inadvertently expose your network to external attacks. That's why it's important to carry out a complete review of the options activated, and disable those that are not strictly necessary for your purposes.

Some features should be avoided or systematically deactivated:

- **UPnP (*Universal Plug and Play*)**:

This function enables the devices on your network to ask the router to open ports automatically. While this facilitates certain uses (online games, connected cameras, etc.), it also opens the door to malicious applications capable of modifying the network configuration without your authorization. UPnP is one of the main causes of unintentional exposure of internal services to the outside world.

- **WPS (*Wi-Fi Protected Setup*)**:

Originally designed to simplify connecting devices to Wi-Fi without entering a password, this system is based on a PIN code that is often weak and easily attacked by brute force. I advise you to disable it.

- **Remote access (*Remote Management*)**:

Some routers allow you to connect to their administration interface from the outside, via the Internet. This feature unreasonably increases your router's attack surface. Disable it completely, unless you have a specific need for remote management. Even then, always use a VPN.

https://planb.academy/tutorials/computer-security/communication/tailscale-9acbd7de-04d9-40f6-ab80-35f0dfedb632

- **Obsolete or insecure protocols**:

Disable any administration services that use plain-text protocols such as Telnet, FTP, unencrypted HTTP or SMBv1. These protocols ensure neither confidentiality nor integrity of exchanged data, and are frequently targeted by malware. If you need local or remote access, only use connections via HTTPS (encrypted interface), SSH or SFTP, as appropriate.

- **Ping WAN / ICMP**:

Some routers respond by default to ICMP requests sent from the outside (`ping` command). This allows an attacker to check that your network is active and accessible. If you don't need it, disable this response in the router's firewall.

Finally, remember to restrict access to the router's administration interface to trusted devices only, limiting its accessibility to specific IP addresses, if the interface so allows. Some firmwares, such as OpenWrt, offer very fine control over these parameters.

### Reinforcing Wi-Fi network security

The Wi-Fi network is often the preferred point of entry for intrusions into a domestic environment. Invisible to the naked eye but accessible from outside the walls of your home, it's an easy target for anyone within range.

The first important step is to choose the right encryption protocol. Always activate "*WPA3-Personal*", the latest and most secure standard. It not only protects the data exchanged, but also prevents certain known attacks.

The name of your Wi-Fi network, called "SSID" (*Service Set Identifier*), should remain neutral. Avoid including your name, address or router brand. A name like `MaisonDupont_WiFi6` already gives too much information to a potential attacker. Prefer a generic name, with no particular meaning. This limits the information available for passive tracking or social targeting.

Another best practice is to create a guest network separate from your main network. This parallel network, often offered natively on modern routers, enables you to provide your guests with an Internet connection without them having access to your other devices (computers, printers, NAS, etc.). It also means you don't have to provide them with your main network password. To go even further, activate client isolation on this guest network: This will also prevent visitors from communicating with each other, further reducing the risks associated with compromised devices.

Finally, adjust the transmitting power of your Wi-Fi access point. By default, many routers emit a very strong signal, sometimes detectable well beyond your walls. This increases your exposure area. In your router's advanced settings, reduce the transmission power to the minimum required to cover your home. If your router allows it, you can also configure automatic Wi-Fi cut-off when not in use.

### Network segmentation

One of the most effective strategies for reinforcing the security of a home network is segmentation. This involves dividing the local network into several independent sub-networks called "VLANs" (*Virtual Local Area Networks*). These VLANs make it possible to isolate different types of device or usage, even if they use the same physical hardware (router, cabling, Wi-Fi terminal, etc.).

Each VLAN functions as a small, autonomous network with its own communication rules. Exchanges between VLANs are blocked by default or strictly controlled. This prevents, for example, a compromised connected TV from reaching your personal computer or NAS. This approach is based on 2 of the fundamental principles of cybersecurity that we have already studied in previous chapters: Compartmentalization and least privilege.

![Network diagram with three VLANs behind one router: computers, connected devices such as cameras and TV, and guests](assets/fr/197.webp)

In concrete terms, here are some examples of segmentation you could do:

- A personal VLAN: For your trusted devices such as computers, smartphones or personal servers. This is the main segment where your sensitive data circulates.

- An IoT VLAN: For connected objects (light bulbs, speakers, cameras, smart TVs, etc.). These devices are often insecure, less up-to-date, and a frequent target for attack. Isolating them considerably reduces the risk of an attacker using them as an entry point to your network.

- A guest VLAN: Reserved for your friends or family when they come to stay with you. It gives access to the Internet, but no access to your private equipment.

Finally, this approach also offers advantages in terms of performance and management: It allows you to prioritize certain types of traffic, apply specific security rules depending on the VLAN (firewall, rate limiting, DNS filtering, etc.), and better monitor abnormal network behavior. It's a practice I highly recommend.

### Advanced DNS management

DNS (*Domain Name System*) is the Internet service that translates human-understandable web addresses (e.g. `planb.network`) into machine-understandable IP addresses. When a device on your network wants to visit a site, it queries a DNS server to obtain the address of the server to contact. By default, these DNS queries are often sent in clear text (unencrypted) to your ISP, enabling it (or a third party such as the government) to see all the sites you visit, even if their content is encrypted via HTTPS.

To enhance your browsing privacy and block certain unwanted content right from the root, you can take control of DNS resolution within your home network. Start by replacing the DNS servers provided by default with more privacy-friendly alternatives such as :

- [Quad9](https://quad9.net/): Includes blocking lists for malicious domains and keeps no long-term logs of names

- [Cloudflare DNS](https://www.cloudflare.com/application-services/products/dns/): Fast and committed to a strict no-logging policy

- [NextDNS](https://nextdns.io/): Highly customizable, with advanced filtering and statistics features

- [AdGuard DNS](https://adguard-dns.io/): Easy to configure, with ad blocking and tracker options

![AdGuard DNS dashboard: protection enabled and a chart of blocked requests over the last 30 days](assets/fr/199.webp)

Next, activate a DNS query encryption protocol to prevent DNS queries from being intercepted or monitored. There are 2 main protocols for doing this:

- **DoH (*DNS over HTTPS*)**: Encapsulates DNS requests in the HTTPS protocol, making them indistinguishable from conventional encrypted web traffic

- **DoT (*DNS over TLS*)**: Creates a specific encrypted channel between your device and the DNS server

- **DoQ (*DNS over QUIC*)**: Transports DNS requests via the UDP-based QUIC protocol

In practical terms, DNS encryption and server switching can be implemented at various levels:

- At application level: Some software applications, such as the Firefox browser, allow you to configure DNS encryption protocols, such as DoH, directly. However, this solution only protects requests made via the application, and not the rest of your computer.

![Firefox Privacy & Security settings in French: DNS over HTTPS active with Quad9, set to Max Protection](assets/fr/198.webp)

https://planb.academy/tutorials/computer-security/communication/firefox-11814cec-3415-4ed9-a06e-f6fda5c9510f
- At operating system level: Some OSes natively integrate encrypted DNS support (DoT or DoH), which secures all DNS requests passing through the system's network stack. This does not, however, secure the entire computer or telephone: Applications can bypass this setting if they are configured to use a different DNS resolver or protocol.

- At network level: DNS encryption can be applied to the entire local network via router configuration. Once again, a router configured for DoH/DoT only sees traffic that is actually sent to it. So a browser configured to contact a remote resolver directly escapes this control. To reduce these loopholes, you need to block port 53 in clear text and restrict unauthorized DoH/DoT destinations via the router's firewall.

Also, ISP-supplied modem routers don't always support these features. In the event of router limitations, there are several alternatives. You can install a manually encrypted DNS client on each device, add a personal router behind the ISP's (capable of handling DNS encryption) or deploy a local DNS server (for example, on a Raspberry Pi) responsible for encrypting and redirecting DNS requests to a secure resolver.


To take things a step further, you can also set up a local DNS filtering solution such as Pi-hole or AdGuard Home.

https://planb.academy/tutorials/computer-security/communication/pi-hole-46a735c5-8af3-4cc3-a2c2-1d4f6a7dc428

These tools act like a small DNS server inside your network, blocking requests to domains known to host advertising, browser trackers, phishing or malicious sites. These tools also allow you to create your own blocking lists or customize filtering according to the devices connected.

![AdGuard and Pi-hole logos, two local DNS filtering tools that block ads, trackers and malicious domains](assets/fr/200.webp)

### Secure remote access via VPN

In some cases, it's useful to be able to access your home network when you're on the move: Consult files on a NAS, use a Bitcoin and Lightning node, access a self-hosted server, or administer your network. However, this remote connection must be secure.

The first tip is to never directly open a port on your router to access a device (e.g. via RDP, SSH or FTP), as this exposes that service to the entire Internet, which constitutes a vulnerability. Automated attacks targeting open ports are numerous.

The solution I recommend is to use a VPN (*Virtual Private Network*), i.e. an encrypted tunnel between your remote device (computer, smartphone, etc.) and your local network. Once connected to the VPN, you can access your home's resources as if you were physically there, and in a secure way.

The two main solutions for private customers are:

- WireGuard: Modern, fast and lightweight
- OpenVPN: Older, but very mature and configurable

https://planb.academy/tutorials/computer-security/communication/wireguard-81fdd0db-b2bd-4a6c-a082-2de269e26779

Here's a complete tutorial on Tailscale, an easy-to-configure VPN solution that uses WireGuard:

https://planb.academy/tutorials/computer-security/communication/tailscale-9acbd7de-04d9-40f6-ab80-35f0dfedb632

You can host this VPN directly on a compatible router, on a small computer (such as a Raspberry Pi) or on a dedicated server at home. You can also install it as a client directly on any device.

But a VPN isn't just for remote access. You can also use a classic VPN client on your devices to encrypt all your outgoing traffic, even when you're away from home (public Wi-Fi, hotel, university, etc.). In this case, your device connects to a third-party VPN server (commercial or self-hosted), which then relays your connections to the Internet. This hides your real IP address from the ISP, protects your data from local spying and avoids certain forms of censorship.

https://planb.academy/tutorials/computer-security/communication/mullvad-968ec5f5-b3f0-4d23-a9e0-c07a3e85aaa8

https://planb.academy/tutorials/computer-security/communication/ivpn-5a0cd5df-29f1-4382-a817-975a96646e68

Finally, it's also possible to set up a VPN directly on your router, allowing you to protect all the devices in your home without having to install a VPN client on each of them.

### Monitoring and detection

Once your network has been properly configured and segmented, it's important to go beyond passive security. Active monitoring of your local network can detect abnormal behavior, unauthorized connections or signs of intrusion. The aim is to spot problems early, before they cause damage.

The first step is to centralize security logs. Every device connected to the network generates logs containing information on connections, errors or suspicious activity. Rather than consulting these logs individually, I recommend sending them to a server capable of grouping, sorting and analyzing them. Solutions such as Graylog or Elastic Stack (ELK) allow you to aggregate these logs into a graphical interface where you can search for specific events, create alerts or visualize network activity.

https://planb.academy/tutorials/computer-security/data/graylog-3a7f0377-1d95-4446-abe0-d7866a551455

Next, carry out regular active scans of your local network, for example with Nmap. This will give you an overview of all the devices on your network, and the ports they have opened. If you identify an unknown device or an unusual service, this could be the sign of an attack.

https://planb.academy/tutorials/computer-security/communication/nmap-862300d7-6dfb-4660-970d-f56a9f58f60d

To go even further, you can install an IDS (*Intrusion Detection System*), or even an IPS (*Intrusion Prevention System*). These tools, such as Suricata or Snort, monitor network flows in real time and detect signatures of known attacks (port scans, injections, suspicious connections, etc.). The IDS warns, while the IPS can automatically block certain actions.

Finally, monitoring bandwidth consumption is also a good indicator of abnormal activity. If a device suddenly consumes a lot of data for no apparent reason, this may betray an unauthorized download, a data leak, or even a compromised device. Tools such as ntopng or vnStat enable you to view incoming and outgoing flows by device.

https://planb.academy/tutorials/computer-security/data/ntopng-77435bd3-674a-4f35-81d9-0a5325bbdcbd

### Backup and resilience

Even with a perfectly secure network, hardware failures, configuration errors or unforeseen events (power failure, power surge, hard disk failure, etc.) can cause data loss or interrupt your services. To guarantee the continuity of your digital environment and avoid starting from scratch in the event of a problem, it's important to implement a backup and resilience strategy.

Start by regularly backing up the configuration of your network equipment, especially the router. These configuration files can often be exported via the administration interface. Keeping a copy allows you to quickly restore a functional system in the event of a device reset or replacement. I also recommend encrypting this backup.

Finally, to improve your network's resilience in the event of power failure, invest in a UPS. This device provides backup power for a few minutes in the event of a power failure, allowing you to continue using the Internet or ensuring that critical devices (NAS, router, Wi-Fi access point, etc.) shut down cleanly. Some models can also send an automatic shutdown command to connected devices when they detect that the battery is low.

By following these few steps, you'll build a robust, secure network environment that respects your privacy.

# Final Section

<partId>28fae323-cce7-405a-be8d-d15739ca74df</partId>

## Reviews & Ratings

<chapterId>9c71cd4c-ee07-422a-8cb0-757412e0202d</chapterId>

<isCourseReview>true</isCourseReview>

## Final examination

<chapterId>1eb4578e-024a-4430-a997-e9faaf96ab28</chapterId>

<isCourseExam>true</isCourseExam>

## Conclusion

<chapterId>4186cd39-6320-43a0-ba2c-ceaac42d2d37</chapterId>

<isCourseConclusion>true</isCourseConclusion>


