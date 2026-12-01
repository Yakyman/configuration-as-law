# Candidate texts

Round 1; all addresses opened on 2026-11-30. Section labels identify excerpts; scope fields identify the managed object.

## C-001
- Title: Immutable Infrastructure Calls for Immutable Architecture: Deploying a Changeless Architecture in the Cloud
- Authors: Anders Mikkelsen; Tor-Morten Grønli; Rick Kazman
- Year: 2019
- Kind: paper (HICSS-52)
- Address: https://pdfs.semanticscholar.org/6aee/e077b194eb2052ea86c8e059322017d6a3b0.pdf
- Scope: cloud software architecture, virtual machines, Docker containers, build/deployment/operations tools.
- Quotation (printed p. 7058, §1 Introduction; S5): ““Desired” is however neither known nor certain.”
- Quotation (printed p. 7059, §1 Introduction; S4): “the architecture running in production is always knowable because it is always unchangeable in its current iteration.”

## C-002
- Title: The Do’s and Don’ts of Infrastructure Code: a Systematic Grey Literature Review
- Authors: Indika Kumara; Martín Garriga; Angel Urbano Romeu; Dario Di Nucci; Damian Andrew Tamburri; Willem-Jan van den Heuvel; Fabio Palomba
- Year: 2021
- Kind: paper (Information and Software Technology; author preprint dated April 3, 2021)
- Address: https://fpalomba.github.io/pdf/Journals/J37.pdf
- Scope: IaC languages and tools managing infrastructure, software/platforms, applications; declarative programming model.
- Quotation (p. 21, §5.2.2 Methods, sentence describing the declarative model; S1): “the developers define the desired end state of the environment and let IaC tools determine how to achieve the defined state.”

## C-003
- Title: Closed- and Open-world Reasoning in DL-Lite for Cloud Infrastructure Security
- Authors: Claudia Cauli; Magdalena Ortiz; Nir Piterman
- Year: 2021
- Kind: paper (KR 2021)
- Address: https://gup.ub.gu.se/file/208720
- Scope: logical model of cloud infrastructure templates before deployment, with template resources and external/boundary resources.
- Quotation (PDF p. 2, §2 Motivation, IaC Modeling; S2): “In fact, had there been any further properties they would have been declared,”

## C-004
- Title: Tortoise: Interactive System Configuration Repair
- Authors: Aaron Weiss, Arjun Guha, Yuriy Brun
- Year: 2017
- Kind: paper (ASE 2017)
- Address: https://people.cs.umass.edu/~brun/pubs/pubs/Weiss17ase.pdf
- Scope: Puppet configuration language/tool managing machines; shell-based repairs to manifests.
- Quotation (p. 625, §I Introduction): “the actual state of the system will no longer match the state specified in the manifest”
- Ideas touched: S5.

## C-005
- Title: Rehearsal: A Configuration Verification Tool for Puppet
- Authors: Rian Shambaugh, Aaron Weiss, Arjun Guha
- Year: 2016
- Kind: paper (PLDI 2016)
- Address: https://weiss.city/pubs/pldi16-rehearsal.pdf
- Scope: Puppet verification tool and filesystem semantics.
- Quotation (p. 422, §4): “the result of some operations may be affected by the state of paths that do not appear in the program itself.”
- Ideas touched: S2, S4, S5.

## C-006
- Title: Synthesizing Mutable Configurations: Setting up Systems for Success
- Authors: Tim Nelson, Natasha Danas, Theophilos Giannakopoulos, Shriram Krishnamurthi
- Year: 2019
- Kind: paper (SEConfig 2019 / ASE Workshops)
- Address: https://cs.brown.edu/people/sk/Publications/Papers/Published/ndgk-synt-mut-config/paper.pdf
- Scope: formal configuration synthesis for state-machine models; devices, servers and administrative role-based access control.
- Quotation (PDF p. 2, §II, “Mutability and Synthesis”): “System administrators may also dynamically reconfigure live systems, limited only by standard operating procedure.”
- Ideas touched: S3, S5.

## C-007 — Verified Execution

- Authors: Fuchsia authors
- Year: undated (accessed 2026-11-30)
- Kind: documentation
- Address: https://fuchsia.dev/fuchsia-src/concepts/security/verified_execution
- Scope: Fuchsia verified execution for end-user builds; the base-only setting is described for some purpose-built devices. Executable code is defined as native machine code, excluding sandboxed and interpreted code.
- Section: Package Management System. Ideas: S3, S7. Exact quotation:

  > only base packages can be loaded into memory with execute rights

- Section: Principles. Ideas: S3, S7. Exact quotation:

  > Policies do not allow one-off, side-loaded code (no “snowflakes”).

## C-008 — RFC-0212: Package Sets

- Authors: [address omitted]
- Year: 2022 submitted; 2023 reviewed
- Kind: design document / RFC
- Address: https://fuchsia.dev/fuchsia-src/contribute/governance/rfcs/0212_package_sets
- Scope: Fuchsia product releases and package sets; the quoted production behavior is contemporaneous with the 2022/2023 RFC, whose proposal extends executable package sets.
- Section: Implementation; executability-enforcement bullet. Ideas: S3, S7. Exact quotation:

  > Only the contents of base packages are executable in production releases today;

## C-009 — Shell scripts & noexec mounts

- Authors: ChromiumOS authors
- Year: undated (accessed 2026-11-30)
- Kind: documentation
- Address: https://new.chromium.org/chromium-os/developer-library/guides/security/noexec-shell-scripts/
- Scope: ChromeOS host operating system and shell execution. The page also documents indirect shell evaluation and developer-mode execution from /usr/local.
- Section: Why do we want noexec mounts?. Ideas: S3, S7. Exact quotation:

  > only one place where code may be executed: the read-only rootfs that is cryptographically verified at all times.

## C-010 — Talos | One Platform for Kubernetes, VMs and […]

- Authors: Sidero Labs
- Year: undated (accessed 2026-11-30)
- Kind: product documentation
- Address: https://www.siderolabs.com/
- Scope: Talos Linux nodes hosting Kubernetes and virtual-machine workloads.
- Section: Security by architecture. Audit evidence by design. / Can’t drift. Ideas: S2, S4. Exact quotation:

  > Every node provably matches its declared state, so “prove your configuration” has a one-line answer.

- Section: One surface to audit. Ideas: S3, S7. Exact quotation:

  > Every action flows through one mutual-TLS API.

## C-011 — Mastering security in your Kubernetes infrastructure with Omni and Talos Linux

- Authors: Kim McMahon
- Year: 2025-08-12
- Kind: essay
- Address: https://www.siderolabs.com/blog/security-in-kubernetes-infrastructure
- Scope: Talos Linux host OS and Omni-managed Kubernetes infrastructure.
- Section: Immutable Kubernetes OS prevents drift and misconfigurations. Ideas: S3, S7. Exact quotation:

  > All changes on Talos Linux must pass through an API, which validates the changes, providing a limited and predictable set of functionality.

## C-012 — API Driven

- Authors: Bottlerocket project
- Year: undated; version 1.59.x (accessed 2026-11-30)
- Kind: documentation
- Address: https://bottlerocket.dev/en/os/1.59.x/concepts/api-driven/
- Scope: Bottlerocket host operating-system image, variants and configuration API.
- Section: API Driven; second paragraph. Ideas: S2, S4. Exact quotation:

  > all installed software for any given image is a known quantity

## C-013 — Supply chain security mechanisms

- Authors: Flatcar Project contributors
- Year: undated (accessed 2026-11-30)
- Kind: documentation
- Address: https://www.flatcar.org/docs/latest/security/supply-chain/
- Scope: Flatcar host OS binaries and image supply chain.
- Section: Validation of OS partition at boot time. Ideas: S2, S3, S7. Exact quotation:

  > No OS binaries exist outside `/usr` and no individual files can be changed.

## C-014 — Security Self-Assessment: Flatcar Container Linux

- Authors: Danielle Tal and Thilo Fromm
- Year: 2023-06-21
- Kind: technical report / self-assessment
- Address: https://tag-security.cncf.io/community/assessments/projects/flatcar/self-assessment/
- Scope: Flatcar host OS; provisioning configuration.
- Section: Initial Provisioning, item 3. Ideas: S3. Exact quotation:

  > While this concept is not enforced - the user is free to modify their configuration after deployment

## C-015 — What is Puppet?

- Authors: Puppet/Perforce.
- Year: undated, current documentation accessed 2026.
- Kind: documentation.
- Address: https://help.puppet.com/core/current/content/puppetcore/what_is_puppet.htm
- Scope: configuration tool and its language, managing operating-system/server resources.
- Ideas: S1.
- Section: main article.

> Puppet code is declarative, which means that you describe the desired state of your systems, not the steps needed to get there.

## C-016 — DSC configuration documents

- Authors: Microsoft.
- Year: undated, DSC 3.0 documentation accessed 2026.
- Kind: documentation.
- Address: https://learn.microsoft.com/en-us/powershell/dsc/concepts/configuration-documents/overview?view=dsc-3.0
- Scope: configuration platform/resource instances on a system.
- Ideas: S1.
- Section: Defining a configuration (example explanation).

> The example document is declarative. It describes the desired state, not how to put the system into that state.

## C-017 — Terraform Language Documentation

- Authors: HashiCorp.
- Year: undated, current documentation accessed 2026.
- Kind: documentation.
- Address: https://developer.hashicorp.com/terraform/language
- Scope: infrastructure configuration language and resource graph.
- Ideas: S1.
- Section: About the Terraform Language.

> The Terraform language is declarative, describing an intended goal rather than the steps to reach that goal.

## C-018 — Use infrastructure as code

- Authors: HashiCorp.
- Year: undated, current documentation accessed 2026.
- Kind: documentation.
- Address: https://developer.hashicorp.com/well-architected-framework/define-and-automate-processes/define/as-code/infrastructure
- Scope: infrastructure topology managed by IaC tools.
- Ideas: S4.
- Section: What is infrastructure as code.

> you can understand your complete infrastructure topology by reading configuration files

## C-019 — Guide to Application Whitelisting, NIST SP 800-167

- Authors: Adam Sedgewick; Murugiah Souppaya; Karen Scarfone.
- Year: 2015.
- Kind: standard/guideline.
- Address: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-167.pdf#page=6
- Scope: host application installation/execution controls and baseline.
- Ideas: S3.
- Section: 2.1 Threats, printed p.2.

> application whitelisting software prevents installation and/or execution of any application that is not specifically authorized for use on a particular host.

## C-020 — Best practices for code signing with App Control for Business

- Authors: Microsoft.
- Year: undated, current documentation accessed 2026.
- Kind: documentation.
- Address: https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/deployment/use-code-signing-for-better-control-and-protection
- Scope: Windows application-control policy, including administrator modification.
- Ideas: S3.
- Section: Sign App Control policies.

> Signing the binary policy helps protect it from unauthorized modification or removal, including by a local administrator.

## C-021 — Manage Approved Apps for Windows Devices with App Control for Business Policy and Managed Installers in Microsoft Intune

- Authors: Microsoft.
- Year: updated 2026-11-16.
- Kind: documentation.
- Address: https://learn.microsoft.com/en-us/intune/device-configuration/endpoint-security/manage-app-control
- Japanese locale also opened: https://learn.microsoft.com/ja-jp/intune/device-configuration/endpoint-security/manage-app-control
- Scope: Windows device application policies; Windows 11 SE education devices.
- Ideas: S3; S7.
- Section for first quotation: Create an App Control for Business policy.
- Section for second quotation: App Control for Business policies for Education tenants; Windows 11 SE.

> Apps that aren't defined as trusted by this policy are blocked from running.

> These policies are automatically deployed and can't be changed.

## C-022 — Use signed policies to protect App Control for Business against tampering

- Authors: Microsoft.
- Year: 2024 (updated 2024-10-01).
- Kind: documentation.
- Address: https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/deployment/use-signed-policies-to-protect-appcontrol-against-tampering
- Scope: Windows signed application-control policy and UEFI Secure Boot.
- Ideas: S3.
- Section: Prepare your App Control policy for signing, Important after step 3.

> Failing to perform this step will leave you unable to modify or disable this policy and will lead to boot failure.

## C-023 — Infrastructure as Code: Managing Servers in the Cloud (InfoQ excerpt)

- Authors: Kief Morris.
- Year: 2016.
- Kind: book.
- Address: https://res.infoq.com/articles/book-infrastructure-as-code/en/resources/excerpt-for-infoq.pdf#page=6
- Scope: infrastructure definition tools and server configuration.
- Ideas: S1.
- Section: Defining Infrastructure Declaratively.

> Declarative definitions are useful when it’s more important to understand what you want.

> The tool then makes the system match your specification.

Section: Defining Infrastructure Declaratively, PDF p.6. Ideas: S1.

## C-024 — Guide for Security-Focused Configuration Management of Information Systems, NIST SP 800-128

- Authors: Arnold Johnson; Kelley Dempsey; Ron Ross; Sarbari Gupta; Dennis Bailey.
- Year: 2011; updated 2019.
- Kind: standard/guideline.
- Address: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf#page=24
- Scope: Baseline configuration of an information system or configuration item; organizational change-control procedures.
- Ideas: S3.
- Section: 2.3.7 BASELINE CONFIGURATION, printed p.11; excerpt from the definition of a baseline configuration.

> that has been formally reviewed and agreed on at a given point in time, and which can be changed only through change control procedures.

## C-025 — Ansible идемпотентный. Алексей Соколов — discussion

- Author: edo1h; VolCh
- Year: 2021
- Kind: technical discussion
- Address: https://habr.com/ru/articles/536340/comments/
- Scope: Ansible management of machine users, repositories and configuration files.

> я не могу, например, сказать «на системе должны быть user1, user2 и всё»

Section: edo1h, 10 January 2021 07:56. Ideas: S2, S5.

> Что не описали — состояние неизвестно.

Section: VolCh, 12 January 2021 02:31. Ideas: S2, S4, S5.

## C-026 — Donnez moi un NixOS à ronger

- Author: saltimbanque; edited by Benoit Sibaud and palm123
- Year: 2025
- Kind: essay
- Address: https://linuxfr.org/news/donnez-moi-un-nixos-a-ronger
- Scope: Whole NixOS operating system.

> La configuration, utilisateurs réseaux paquets services saucisson fromage, tout est déclaré dans un fichier /etc/nixos/configuration.nix.

Section: Déclaratif. Ideas: S2.

## C-027 — Por qué migré todo mi laboratorio a NixOS: cuatro máquinas, un repositorio y lo que costó

- Author: Efrain Garay
- Year: 2026
- Kind: essay
- Address: https://efraingaray.com/blog/por-que-migre-todo-a-nixos/
- Scope: Four NixOS machines managed from one flake.

> Si algo no está escrito, no existe, y lo que instalé a mano en el sistema desaparece en el próximo cambio.

Section: Qué cambia con NixOS. Ideas: S2, S3.

## C-028 — Linux-Distributionen verstehen: Einsatzbereiche, Systemkonzepte und Unterschiede

- Author: Andreas Moor
- Year: not stated; accessed 2026
- Kind: essay
- Address: https://andreas-moor.de/linux-distributionen-verstehen-einsatzbereiche-systemkonzepte-und-unterschiede/
- Scope: Classification of whole Linux operating systems.

> Bei deklarativen Systemen wird der gewünschte Zustand beschrieben: beispielsweise welche Pakete vorhanden, welche Dienste aktiviert und welche Benutzer eingerichtet sein sollen.

Section: Deklarative Systeme. Ideas: S1.

## C-029 — 常见问题 FAQ — NixOS & Flakes Book

- Author: NixOS & Flakes Book contributors; individual author not stated on opened page
- Year: not stated; accessed 2026
- Kind: online book
- Address: https://nixos-and-flakes.thiscute.world/zh/faq/
- Scope: Whole NixOS operating system and system snapshots.

> NixOS 只能保证在声明式配置中声明的所有内容都是可复现的，而其他未声明式配置覆盖到的系统状态是不受它管辖的。

Section: NixOS 的回滚能力与 btrfs / zfs 系统快照回滚有何不同？. Ideas: S2.

## C-030 — 僕のNixOS＋COSMICデスクトップ環境の全設定を公開します。（解説付き）

- Author: はたけっち｜テック＆ガジェット雑学
- Year: 2026
- Kind: essay
- Address: https://note.com/hatake716/n/n4e90502e4720
- Scope: Whole NixOS desktop machine.

> NixOSの最大の特徴は、「現在のシステムの状態を一つの設定ファイル（群）で完全に定義できる」という点にあります。

Section: 今回公開する設定ファイルについて. Ideas: S2, S4.

## C-031 — App Control for Business を使用したスクリプトの適用

- Author: Microsoft
- Year: 2026 (updated 2 November)
- Kind: documentation
- Address: https://learn.microsoft.com/ja-jp/windows/security/application-security/application-control/app-control-for-business/design/script-enforcement
- Scope: Windows App Control execution policy and script hosts.

> App Control ポリシーで非対応スクリプト ホストの実行が許可されている場合は、すべてのスクリプトがそのホストを通じて暗黙的に実行されることを許可します。

Section: アプリ コントロールによって直接制御されないスクリプト. Ideas: S3, S6, S7.

## C-032 — Seeking Closure in an Open World: A Behavioral Agent Approach to Configuration Management
- Authors: Alva Couch; John Hart; Elizabeth G. Idhaw; Dominic Kallas
- Year: 2003
- Kind: paper (LISA 2003)
- Address: https://www.usenix.org/legacy/publications/library/proceedings/lisa03/tech/full_papers/couch/couch_html/index.html
- Scope: configuration-management model of closures/subsystems; worked design of a web-server appliance, with administrator interfaces and gatekeeper conduits.
- Quotation (§An Ideal Closure / Isolation; S3): “remove normal users and normal configuration tools from the system”
- Quotation (§An Ideal Closure / Conduits; S3): “Conduits are the sole interface between the administrator and the closure.”

## C-033 — Declarative system configurations
- Authors: John D. DeTreville (inventor); Microsoft (original assignee)
- Year: 2014 publication US8892694B2; filing 2005; application publication 2007
- Kind: patent
- Address: https://patents.google.com/patent/US8892694B2/en
- Scope: system model producing a configured computer-system instance, including kernel and applications; model evaluation and system policies.
- Quotation (Detailed Description, discussion of Figure 2; S2): “the declarative system model 205 completely, precisely, and specifically defines a system.”
- Quotation (claim 9; S3): “the system instance is unchangeable once created”

## C-034 — Introduction — arch-workstation
- Authors: EnigmaCurry (site attribution)
- Year: publication date unstated; page build dated 2026-11-10
- Kind: online book
- Address: https://book.rymcg.tech/arch-workstation/introduction/
- Scope: Linux workstations, comparing configuration-based system construction and reproducibility.
- Quotation (§Declarative, or reproducible?; S1): “A declarative system is built from its configuration;”

## C-035 — LCFG For Mac OS X
- Authors: Angus W Hardie
- Year: 2003 (28 May)
- Kind: undergraduate project report (University of Edinburgh, Division of Informatics)
- Address: https://www.lcfg.org/doc/hardie.pdf
- Scope: LCFG configuration-management system for Mac OS X machines; classification of machine-configuration tools.
- Quotation (printed p. 5, §1.5.2 Declarative or Procedural?; S1; source line break retained):

> A declarative system has an explicit, declarative description of the required con-
> figuration.

## C-036 — Imperative vs. Declarative Change Workflows with Dominic Hutton & Niccolo' Cascarano
- Authors: Dominic Hutton; Niccolo' Cascarano; hosts Steve McGhee and Jordan Greenberg
- Year: unstated on transcript; accessed 2026-11-30
- Kind: talk / podcast transcript (Google SRE Prodcast, season 3 episode 13)
- Address: https://sre.google/prodcast/transcripts/sre-prodcast-03-13/
- Scope: SRE configuration and continuous-delivery workflows; Spinnaker, Kubernetes, infrastructure fleets.
- Quotation (opening definitions exchange, Jordan Greenberg; S1): “in a declarative system, you produce the data for.”
- Quotation (following Kubernetes example, Niccolo' Cascarano; S1): “This is the intended state. Please reach it based on your own internal logic”

## C-037 — IncusOS documentation
- Authors: Linux Containers / IncusOS contributors
- Year: undated; accessed 2026-11-30
- Kind: documentation
- Address: https://linuxcontainers.org/incus-os/docs/main/
- Scope: IncusOS host operating system, running Incus containers and virtual machines; management interface.
- Quotation (Introduction, third paragraph; S3, S7): “no local or remote shell, only an authenticated REST API to access Incus and manage the OS through it.”

## C-038 — Debugging — IncusOS documentation
- Authors: Linux Containers / IncusOS contributors
- Year: undated; accessed 2026-11-30
- Kind: documentation
- Address: https://linuxcontainers.org/incus-os/docs/main/reference/debugging/
- Scope: IncusOS host debugging API; developer-provided recovery/information-collection scripts.
- Quotation (§Signed debug scripts; S3, S7): “Such a script is S/MIME-signed and IncusOS only runs it after verifying its signature.”

## C-039 — Technologies for Large-Scale Configuration Management
- Authors: Paul Anderson; George Beckett; Kostas Kavoussanakis; Guillaume Mecheneau; Peter Toft
- Year: 2002 (revision 1.0, 9 December)
- Kind: technical report (GridWeaver)
- Address: https://scispace.com/pdf/technologies-for-large-scale-configuration-management-4svrm7w3pm.pdf
- Source form: primary report PDF mirrored by SciSpace.
- Scope: configuration management of whole machines and computational infrastructures; classification of configuration-tool designs.
- Quotation (printed p. 15, §2.3.3 Declarative vs. procedural; S1; source line breaks retained):

> Some tools provide a very explicit, declarative description of the desired configuration
> which the tool attempts to instantiate on the real hardware.

# Round 2 — candidate texts

All addresses opened on 2026-11-30. Scope and section fields describe the subject of each quotation.

## C-040 — Pre-deployment Description Logic-based Reasoning for Cloud Infrastructure Security

- Authors: Claudia Cauli
- Year: 2022
- Kind: PhD thesis (University of Gothenburg; Technical Report 219D)
- Address: https://claudiacauli.com/wp-content/uploads/2022/05/claudiacauli_phd_thesis.pdf
- Scope: logical modeling of pre-deployment cloud infrastructure; nodes within an IaC configuration and nodes in an external environment.
- Quotation (printed p.11, §1.3.1 Incomplete Knowledge and the Open-World; S2; source line break retained):

> assume that the knowledge we have for nodes in the scope of a given config-
> uration file is complete

## C-041 — Reliable Infrastructure as Code for Decentralized Organizations

- Authors: Daniel Sokolowski
- Year: 2024
- Kind: PhD thesis (University of St. Gallen; dissertation 5462)
- Address: https://dsoko.de/publications/2024_Reliable-Infrastructure-as-Code-for-Decentralized-Organizations.pdf
- Scope: classification of IaC approaches; infrastructure provisioning/configuration and deployment engines; model of resource graphs.
- Quotation (printed p.18, §2.1.1 Categorization of Infrastructure as Code Approaches, Declarative vs. Imperative IaC; S1):

> declarative IaC approaches, developers describe the target state (also: desired state),

- Quotation (printed p.18, same paragraph, deployment-engine behavior; S1; source line break retained):

> automatically derives and executes the required
> actions.

## C-042 — Automated Deployment and Management of Scalable Kubernetes Clusters: A Zero-Touch Solution for On-Premises Virtualized Environments

- Authors: Filippo Vladimir Scapin
- Year: academic year 2024/2025
- Kind: master's thesis (Ca' Foscari University of Venice)
- Address: https://unitesi.unive.it/bitstream/20.500.14247/25803/1/final_filippo_vladimir_scapin_thesis.pdf
- Scope: on-premise virtualized Kubernetes cluster; Terraform, Ansible, Proxmox and cloud-init deployment workflow; version-controlled infrastructure code.
- Quotation (printed p.45, §5.6 Single Source of Truth; S8; source line break retained):

> the declarative code files serve as the definitive, authoritative repre-
> sentation of the system’s desired state.

## C-043 — Immutable Operating Systems: A Survey

- Authors: Sebastian Böhm; Guido Wirtz
- Year: 2023
- Kind: paper (ZEUS 2023; CEUR Workshop Proceedings volume 3386, pp.52–60)
- Address: https://ceur-ws.org/Vol-3386/paper9.pdf
- Scope: server/container-host Linux distributions; runtime modification of OS files and writable directories; openSUSE MicroOS, Fedora CoreOS, Flatcar, Bottlerocket and Talos Linux.
- Quotation (printed p.56, §5.2 Use Cases and Limitations; S3):

> The modification of the root file system is not possible during runtime. Only selected locations are allowed to be written

## C-044 — Solving the Starting Problem: Device Drivers as Self-Describing Artifacts
- Authors: Michael F. Spear; Tom Roeder; Orion Hodson; Galen C. Hunt; Steven Levi
- Year: 2006
- Kind: paper (EuroSys 2006)
- Address: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/eurosys2006_solvingthestartingproblem.pdf
- Scope: Singularity OS application abstraction and device-driver manifests; installation includes verification, native compilation and signing. The Vesta passage discusses a tool running above an OS.
- Quotation (PDF p.4, §2.2 Installation; S3, S7):

> abstraction to prevent uninstalled applications from executing

- Quotation (PDF p.11, §5.3 Declarative Configuration; S2, S3):

> Vesta cannot guarantee that
> it installed all runnable software on a given system.

## C-045 — RFC-0145: Eager package updates
- Authors: [address omitted]; [address omitted]
- Year: 2021 (submitted October 15; reviewed December 13)
- Kind: design document / RFC
- Address: https://fuchsia.dev/fuchsia-src/contribute/governance/rfcs/0145_eager_package_updates
- Scope: Fuchsia production user* builds; proposed executable package sets are base, Omaha-managed packages marked executable in resolver configuration, and the existing static-packages allowlist. Per-product updatable-package configuration originates in vbmeta.
- Quotation (§Controls on executability, second list item; S3, S7):

> managed by Omaha and configured as executable in pkg-resolver configuration

- Quotation (§Where to check for an update (repository configurations); S3, S7):

> No runtime configuration is currently possible;

## C-046 — RFC-0154: Subpackages
- Authors: [address omitted]; [address omitted]
- Year: 2022 (submitted January 25; reviewed March 23)
- Kind: design document / RFC
- Address: https://fuchsia.dev/fuchsia-src/contribute/governance/rfcs/0154_subpackages
- Scope: Fuchsia package hierarchies; parent and descendants originate from one package store and belong to one package set, including base or universe.
- Quotation (§Security considerations / Auditability and Executability; S3, S7):

> Using the same package set means all packages in a subpackage hierarchy are subject to the same executability policy.

## C-047 — RFC-0167: Packages in early userspace bootstrapping
- Authors: [address omitted]
- Year: 2022 (submitted May 10; reviewed June 13)
- Kind: design document / RFC
- Address: https://fuchsia.dev/fuchsia-src/contribute/governance/rfcs/0167_early_boot_packages
- Scope: Fuchsia bootfs image and early-boot components; proposal migrates boot components to packages and rejects unpackaged boot URLs after migration.
- Quotation (§Backwards Compatibility; S3, S7):

> There is no smaller granularity for updating units of execution within the bootfs than the entire bootfs at once.

## C-048 — ChromeOS Security Severity Guidelines
- Authors: ChromiumOS authors
- Year: undated; accessed 2026-11-30
- Kind: documentation
- Address: https://www.chromium.org/chromium-os/developer-library/guides/bugs/security-severity-guidelines/?tab=t.0
- Scope: ChromeOS on supported production devices in verified mode. The document separately describes sandboxed third-party applications and developer mode.
- Quotation (§ChromeOS Security Model; S3, S7):

> No untrusted native code execution on ChromeOS.

- Quotation (§ChromeOS Security Model; S3, S7):

> The ChromeOS image booted in verified mode is considered trusted code, i.e., code we build and release.

## C-049 — Running Custom Containers Under ChromeOS
- Authors: ChromiumOS authors
- Year: undated; accessed 2026-11-30
- Kind: documentation
- Address: https://www.chromium.org/chromium-os/developer-library/guides/containers/containers-and-vms/
- Scope: ChromeOS first-party Crostini/Linux application environment and its VM boundary; user-created containers and custom VM kernels.
- Quotation (opening paragraph; S3, S7):

> we support running arbitrary code inside of VMs in ChromeOS.

- Quotation (§Security; S3, S7):

> everything inside of the VM is considered untrusted.

## C-050 — Verified Boot
- Authors: ChromiumOS authors
- Year: undated; accessed 2026-11-30
- Kind: design document
- Address: https://www.chromium.org/chromium-os/chromiumos-design-docs/verified-boot/
- Scope: Chromium OS boot chain and root filesystem integrity; mutable user data and system configuration are separately discussed under Known weaknesses of verified boot.
- Quotation (§Abstract; S3, S7):

> Verified boot strives to ensure that all executed code comes from the Chromium OS source tree, rather than from an attacker or corruption.

## C-051 — Security in ChromeOS
- Authors: ChromiumOS authors
- Year: undated; accessed 2026-11-30
- Kind: documentation / security architecture whitepaper
- Address: https://www.chromium.org/chromium-os/developer-library/reference/security/security-whitepaper/
- Scope: ChromeOS host kernel/root boundary, verified root partition, and user-installed Linux applications isolated in virtual machines.
- Quotation (§Root versus the OS kernel; S3, S7):

> Module loading from outside the verified root partition is disallowed.

- Quotation (§What ChromeOS security means for organizations; S3, S7):

> With ChromeOS, endpoint integrity is provided by default.

## C-052 — Frequently asked questions
- Authors: Sidero Labs
- Year: undated; accessed 2026-11-30
- Kind: documentation / FAQ
- Address: https://www.siderolabs.com/faq
- Scope: Talos Linux machines and Omni-managed clusters; configuration and lifecycle APIs.
- Quotation (§About Sidero, Talos Linux, and Omni / What does "API Managed" mean in Talos Linux and Omni?; S2, S3, S7):

> Talos Linux and Omni treat all configuration and lifecycle operations, including machines, patches, upgrades, and access, as declarative API resources.

## C-053 — Talos 1.15.0-beta.0
- Authors: smira (Andrey Smirnov); Sidero Labs
- Year: 2026-11-10
- Kind: documentation / release announcement
- Address: https://github.com/siderolabs/talos/discussions/14915
- Scope: Talos host API controlling the power state of declared virtual machines; start/stop commands require os:admin or os:operator.
- Quotation (§Virtual Machine Power Control; excerpt describing start and stop; S2, S3, S4):

> override the virtual machine's power state until the node reboots, without changing the machine configuration.

## C-054 — Talos 1.0.0-beta.3
- Authors: smira (Andrey Smirnov); Sidero Labs
- Year: 2022-03-25
- Kind: documentation / release announcement
- Address: https://github.com/siderolabs/talos/discussions/5209
- Scope: Talos host machine configuration and platform-provided networking in this release.
- Quotation (§Machine Configuration; S2, S4):

> Talos now preserves machine configuration as it was submitted to the node.

- Quotation (§Platform Support; excerpt; S2, S3):

> Network configuration is performed independent of the machine configuration presence,

## C-055 — Shared API
- Authors: IncusOS contributors
- Year: undated; page last updated 2026-11-30
- Kind: documentation
- Address: https://linuxcontainers.org/incus-os/docs/main/reference/applications/shared-api/
- Scope: IncusOS host applications; API operations for configuration, application execution, version changes, backup and restoration.
- Quotation (§Stopping and starting the application; S2, S3, S4):

> A stopped application stays stopped until it is started again or the system is rebooted.

## C-056 — System recovery
- Authors: IncusOS contributors
- Year: undated; page last updated 2026-11-30
- Kind: documentation
- Address: https://linuxcontainers.org/incus-os/docs/main/reference/recovery/
- Scope: IncusOS host recovery mode; external RESCUE_DATA partition containing hotfix script and OS/application update files.
- Quotation (§Recovery mode; S3, S7):

> Both the hot-fix script and update metadata JSON file must be properly signed by the same certificate used to distribute normal IncusOS updates.

## C-057
- Title: aconfmgr: A configuration manager for Arch Linux
- Authors: CyberShadow / aconfmgr authors
- Year: current README undated; license attribution 2016–2018; accessed 2026
- Kind: documentation
- Address: https://github.com/CyberShadow/aconfmgr/blob/master/README.md
- Scope: configuration-management tool for an Arch Linux machine; installed packages and filesystem configuration, with explicit ignored paths/packages and manual edits.
- Quotation (§Comparisons / aconfmgr vs. Puppet/Ansible; S2): “the absence of an item in the configuration file indicates its absence on the system.”
- Quotation (§Ignoring files, example; S6): `IgnorePath '/var/lib/pacman/local/*'`
- Quotation (§Ignoring packages, example; S6): `IgnorePackage linux-git`

## C-058
- Title: Development Environment as Code: Core Concept
- Authors: InfraGap (individual author not stated)
- Year: undated; accessed 2026
- Kind: essay / documentation
- Address: https://infragap.com/core-concept/
- Scope: development environments on laptops, VMs or containers; environment definitions and imperative lifecycle setup.
- Quotation (§Declarative vs Imperative: Why the Distinction Matters; S6): “a declarative outer shell with a small imperative escape hatch inside it, and that is fine.”
- Quotation (§Documentation, Script, Definition; table column “Can it answer \"what is installed?\"”, Declarative definition row; S4): “Yes - the definition is the answer”

## C-059
- Title: How I Made My Homelab Declarative
- Authors: Pragalva Sapkota
- Year: 2026-07-04
- Kind: essay
- Address: https://pragalva.me/blog/how-i-made-my-homelab-declarative/
- Scope: GitOps-managed Kubernetes homelab cluster, with Talos machine configuration applied separately and a directory outside reconciliation.
- Quotation (§The repository layout; S6): “`lab-experiments/` is the escape hatch: a place to try things without the reconciler ever touching them.”

## C-060
- Title: system.yaml
- Authors: blendOS contributors
- Year: undated in inspected excerpt; accessed 2026
- Kind: documentation
- Address: https://blendos.co/reference/configs/system/
- Scope: blendOS host configuration file, inherited tracks, package/service lists and build commands; page distinguishes host configuration from application use.
- Quotation (opening description; S2): “Manage your whole system with one file.”
- Quotation (§Reference / commands; S6): “A list of commands to be run as `root` during build”

## C-061
- Title: akshara
- Authors: Asterisk / blendOS contributors
- Year: 2025-06-24
- Kind: documentation
- Address: https://blendos.co/reference/utils/akshara/
- Scope: blendOS v4 host-system builder, replacing the host at reboot and preserving user application/storage domains.
- Quotation (§What is akshara?; S2, S7): “`akshara` is a tool for turning a config file (`system.yaml`) into a fully built system.”
- Quotation (§What is akshara?; S2): “(user folders, containers and Flatpaks are preserved).”

## C-062
- Title: Immutability
- Authors: Asterisk / blendOS contributors
- Year: 2025-04-26
- Kind: documentation
- Address: https://blendos.co/reference/nerdy-stuff/immutability/
- Scope: blendOS host filesystem, including writable system and user paths supplied by the system.
- Quotation (numbered list, item 3; S3, S7): “`/etc/`, the user's home folder and `/usr/local` remain writeable”

## C-063
- Title: blendOS: An immutable & atomic Arch Linux-based distribution
- Authors: Rudra Saraswat
- Year: 2024-08-24 (Opportunity Open Source Conference)
- Kind: talk slides
- Address: https://events.canonical.com/event/89/contributions/459/attachments/255/367/blendOS.pdf
- Metadata address: https://events.canonical.com/event/89/contributions/459/
- Scope: blendOS host filesystem immutability, atomic rebuilds and container application installation.
- Quotation (slide 3, Immutability, item 03; PDF line breaks retained; S3, S7):

> /etc/ is kept read-write.
> Containers can be
> created to install
> standard packages.

## C-064 — Experiences and Challenges of Large-Scale System Configuration
- Authors: Paul Anderson; George Beckett; Kostas Kavoussanakis; Guillaume Mecheneau; Jim Paterson; Peter Toft
- Year: 2003 (revision 1.0, March 26)
- Kind: technical report (GridWeaver)
- Address: https://www.academia.edu/19046432/Experiences_and_Challenges_of_Large_Scale_System_Configuration
- Source form: primary report text reproduced at Academia.edu.
- Scope: projected configuration-management system for an academic site's workstations and servers; the quoted passage is a projected use case.
- Quotation (printed p.30, §3.1.2 Configuration; S2):

> The configuration tool includes a model of the entire site

- Quotation (printed p.30, §3.1.2 Configuration; S2, S4):

> Configuration changes are reflected immediately in changes to the actual fabric.

## C-065 — SmartFrog meets LCFG: Autonomous Reconfiguration with Central Policy Control
- Authors: Paul Anderson; Patrick Goldsack; Jim Paterson
- Year: 2003
- Kind: paper (LISA 2003)
- Address: https://www.usenix.org/legacy/publications/library/proceedings/lisa03/tech/full_papers/anderson/anderson_html/index.html
- Scope: configuration management of Unix workstations and distributed infrastructure; node profiles, software repositories and autonomous changes controlled by central policy.
- Quotation (§Background / LCFG, third architecture bullet; S2):

> The profile defines explicitly all the configuration parameters (called resources) for a particular node.

- Quotation (§Background / LCFG, paragraph following architecture description; S4):

> complete configuration information is always available

## C-066 — CFEngine and the Enterprise
- Authors: CFEngine project; individual authors not identified on inspected page
- Year: undated; CFEngine 2 documentation archive, accessed 2026-11-30
- Kind: documentation / technical essay
- Address: https://docs.cfengine.com/docs/archive.bak/cf2-enterprise.html
- Scope: policies and actual configurations of Unix, Linux and Windows hosts managed by CFEngine.
- Quotation (§2.1 Fundamental CFEngine Concepts, Policy definition; S5):

> specification of what we want a host to be like

- Quotation (§2.1 Fundamental CFEngine Concepts, Configuration definition; S5):

> The configuration of a host is the actual state of its resources,

## C-067 — Blocking and allowing applications by using fapolicyd
- Authors: Red Hat
- Year: undated; RHEL 9 Security hardening documentation, accessed 2026-11-30
- Kind: documentation
- Address: https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/security_hardening/assembly_blocking-and-allowing-applications-using-fapolicyd_security-hardening
- Scope: host application-execution policy, RPM trust database and additional applications; deployment and custom rules for the fapolicyd service.
- Quotation (§14.1 Introduction to fapolicyd / Components and trust; S3):

> Other ways of adding applications require the creation of custom rules and restarting the `fapolicyd` service.

## C-068 — Restricting the execution of applications by using the fapolicyd RHEL system role
- Authors: Red Hat
- Year: undated; RHEL 8 documentation, accessed 2026-11-30
- Kind: documentation
- Address: https://docs.redhat.com/ko/documentation/red_hat_enterprise_linux/8/html/automating_system_administration_by_using_rhel_system_roles/restricting-the-execution-of-applications-by-using-the-fapolicyd-rhel-system-role_automating-system-administration-by-using-rhel-system-roles
- Source language: English body on the Korean locale page.
- Scope: application allowlisting on RHEL hosts configured by an Ansible system role; ordinary-user and root execution.
- Quotation (Chapter 9 introduction, Important notice; S3):

> The `fapolicyd` service prevents only the execution of unauthorized applications that run as regular users, and not as `root`.

## C-069 — Hardware Support for Malware Defense and End-to-End Trust
- Authors: Richard Boivie; Ek Ekanadham; Bhushan Jain; Eric Hall; Guerney Hunt; Mohit Kapur; Mehmet Kayaalp; Elaine Palmer; Dimitrios Pendarakis; David Safford; Ray Valdez
- Year: 2017 (February)
- Kind: final technical report (IBM; AFRL-RI-RS-TR-2017-021)
- Address: https://wiki.raptorcs.com/w/images/f/f0/AFRL-RI-RS-TR-2017-021.pdf
- Scope: implemented IMA locking extension demonstrated on Fedora 20; protects the trusted computing base after boot and updates, while user processes and applications continue operating.
- Quotation (printed p.20, §4.1.4 Changes to the Original Plan, IMA paragraph; S3, S7; source line break retained):

> TCB files cannot be replaced or changed in any way, even by a root privileged
> attacker.

- Quotation (printed p.20, §4.1.4, following sentence; S3):

> under IMA policy control.

## C-070 — Infrastructure as Code: Dynamic Systems for the Cloud Age, second edition
- Authors: Kief Morris
- Year: 2020 (December second edition; inspected copy includes January 2021 revision)
- Kind: book
- Address: https://studylib.net/doc/28432475/infrastructure.as.code.2nd.edition.kief.morris.oreilly.97...
- Metadata address: https://www.oreilly.com/library/view/infrastructure-as-code/9781098114664/ch04.html
- Source form: primary book text mirrored at StudyLib; publisher page supplied edition metadata and contents.
- Scope: infrastructure and server configuration code; continuous synchronization and immutable-server operating patterns, including manual access and drift.
- Quotation (printed p.47, Chapter 4, Code as Documentation; S4):

> always an accurate and updated record of your system:

- Quotation (printed p.196, Chapter 12, Pattern: Immutable Server / Consequences; S3, S5):

> Despite the name, immutable servers do change.


# Round 3 — candidate texts

All addresses opened on 2026-11-30.

## C-071 — Immutable Linux Distributionen mit LinuxKit
- Authors: Kilian Rothmund
- Year: 2020 (PROMIS 2020 proceedings designation)
- Kind: paper (OMI seminars, Ulm University; article 2, pp.2:1–2:10)
- Address: https://d-nb.info/1239737041/34
- Scope: immutable-server requirements and LinuxKit-generated operating-system images; configuration is distinguished from mutable application data.
- Quotation (p.2:3, §2.2, R1; S2; source line break retained):

> Die erstellten Images müssen über eine oder mehrere Dateien
> beschreibbar sein.

- Quotation (p.2:2, §2 opening; S3; source line break retained):

> Modifikationen eines Servers nicht
> zuzulassen.

## C-072 — Security Design
- Authors: LinuxKit project contributors
- Year: undated; accessed 2026-11-30
- Kind: documentation / design document
- Address: https://github.com/linuxkit/linuxkit/blob/master/docs/security.md
- Scope: LinuxKit base system, immutable root filesystem and prebuilt system containers; mutable container data and stateful partitions; no default login and optional getty/sshd service containers.
- Quotation (§Immutable Infrastructure; S3, S7):

> system configuration and sensitive files cannot be modified after boot.

- Quotation (§Login; optional getty service container; S6):

> enabling login on console using a `linuxkit/getty` service container,

- Quotation (§Login; optional getty service container; S6):

> not created by default.

## C-073 — Configuration Management of Distributed Systems over Unreliable and Hostile Networks
- Authors: Tero Karvinen
- Year: 2023 (November submission; repository cover copyright 2024)
- Kind: PhD thesis (University of Westminster)
- Address: https://terokarvinen.com/palvelinten-hallinta/Karvinen-2023-Configuration-Management-of-Distributed-Systems-over-Unreliable-and-Hostile-Networks.pdf
- Scope: configuration-management tools managing networks of computers; declarative configuration languages and imperative idempotent Conftero.
- Quotation (printed p.110, §4.12 Defining Configuration; S1; source line break retained):

> In contrast to regular imperative programming, declarative programs are not
> run in a specific order.

- Quotation (printed p.10, §2.1.1 Definition and Qualities of Configuration Management Systems; S8):

> provide a single source of truth.

## C-074 — Evaluating Talos Linux for Department of War Kubernetes Deployments
- Authors: Matthew Heckathorn
- Year: 2025 (November)
- Kind: technical report (CMU SEI)
- Address: https://www.sei.cmu.edu/documents/6456/Evaluating-Talo-Linux-for-Department-of-War-Kubernetes-Deployments_-_Copy.pdf
- Scope: Talos Linux host configuration and filesystem; the report describes persistent writable /var used by Kubernetes separately from the immutable source image.
- Quotation (p.4, Key Security Benefits to Using Talos Linux; S3; source line break retained):

> Talos, and other immutable OSes, avoid configuration drift through
> disallowing modifications to systems in place.

- Quotation (p.4, same paragraph; S2, S3):

> single YAML-based configuration file

## C-075 — Disk Encryption on Talos Operating System
- Authors: Parinaz Avaznejad
- Year: 2021 (December10)
- Kind: master's thesis (Aalto University)
- Address: https://aaltodoc.aalto.fi/server/api/core/bitstreams/35353443-2a00-4d71-bd50-55a22b7c4b2f/content
- Scope: Talos host OS filesystem and machine configuration, with writable EPHEMERAL and STATE partitions; thesis studies disk encryption.
- Quotation (printed p.9, Introduction; S3):

> new binaries cannot be added to the OS filesystem during runtime.

- Quotation (printed p.19, §2.1.2 Talos configuration file; S2):

> This document contains all the options required to set up a machine.

## C-076 — Security question: EPHEMERAL is not wiped on Talos upgrade or reboot
- Authors: parisnakitakejser (question); smira / Andrey Smirnov (quoted reply)
- Year: 2026 (November5–6)
- Kind: project technical discussion
- Address: https://github.com/siderolabs/talos/discussions/14854
- Scope: Talos upgrade/reboot/reset API orchestration and persistent EPHEMERAL storage. Quoted text is the maintainer reply.
- Quotation (smira reply November5,2026; S2, S3, S7):

> Talos upgrade never wipes anything, in fact it doesn't do anything besides replacing the boot assets.

## C-077 — Talos 1.15.0-beta.1
- Authors: Sidero Labs contributors; release signed Andrey Smirnov
- Year: 2026 (November26)
- Kind: documentation / release announcement
- Address: https://github.com/siderolabs/talos/releases/tag/v1.15.0-beta.1
- Scope: Talos-managed virtual machine disk files and storage-pool configuration; retained files after removing disk declarations.
- Quotation (§Blank Virtual Machine Disks; S2):

> removing the disk from the configuration leaves the data in place,

- Quotation (§Blank Virtual Machine Disks; S4):

> Inspect the pool's backing directory to discover retained files

## C-078 — Omni 1.13.0
- Authors: Sidero Labs contributors; release signed Utku Özdemir
- Year: 2026 (October28)
- Kind: documentation / release announcement
- Address: https://github.com/siderolabs/omni/releases
- Scope: Omni-managed Talos machine configuration; install.image field removal and upgrade image supplied by Omni.
- Quotation (§Install Image in the Machine Configuration; S2, S4):

> upgrades always get their image from Omni,

- Quotation (§Install Image in the Machine Configuration; S2, S4):

> It looked like the image Talos upgrades with, which it is not.

## C-079 — Extending the Linux Integrity Subsystem for TCB Protection
- Authors: David Safford; Mimi Zohar
- Year: 2014
- Kind: talk slides
- Address: https://kernsec.org/files/lss2014/safford_tcb_integrity.pdf
- Scope: proposed IMA locking extension protecting Linux trusted computing base files; threat model trusts physical access and assumes secure boot with signature appraisal.
- Quotation (slide 12, Proposed Additions; S3):

> By default, IMA enforces “lock” actions

- Quotation (slide 12, Proposed Additions; S3; source line break retained):

> Unlocking implies boot to singleuser mode, and only signed
> code will execute

## C-080 — [PATCH 4/7] ima: Introduce appraise_exec_tcb and appraise_tmpfs policies
- Authors: Roberto Sassu
- Year: 2021-04-09
- Kind: technical patch/email
- Address: https://lkml.indiana.edu/hypermail/linux/kernel/2104.1/02458.html
- Scope: proposed Linux IMA policies selected through kernel command line; execution/mmap appraisal and removal of tmpfs/ramfs exclusions.
- Quotation (opening rationale paragraph; S3; source line breaks retained):

> The first appraises files executed or mmapped, as
> opposed to files owned by root, requiring in addition a digital signature.

## C-081 — Need for Trustworthy Systems
- Authors: Cisco
- Year: 2023-03-31 (updated)
- Kind: documentation; IOS XR Release 7.9.x System Security Configuration Guide for Cisco NCS 540 Series Routers
- Address: https://www.cisco.com/c/en/us/td/docs/iosxr/ncs5xx/system-security/79x/b-system-security-cg-79x-ncs540/implementation-of-trustworthy-systems.html
- Scope: IOS XR router runtime integrity policy; the chapter also documents unsigned script execution, container images and third-party RPM installation through rpm.
- Quotation (§IMA Policy, Note; S3, S7):

> IMA policy is protected at runtime – it cannot be read or modified.

- Quotation (§Third-Party RPMs; S3, S7):

> However, Third-Party RPMs can still be installed using the rpm command.

## C-082 — Enforcing Runtime Integrity Checks in OL9 with IMA
- Authors: Eric Snowberg
- Year: 2024-04-11
- Kind: technical essay
- Address: https://blogs.oracle.com/linux/runtime-integrity-checks-with-ima
- Scope: opt-in Oracle Linux 9 IMA appraisal; sample policy restricts uid1000 binaries, with signed Oracle packages and root keyring restrictions. Signature extended attributes require installation of rpm-plugin-ima.
- Quotation (§Setting up IMA Policy; S3):

> Until the machine is rebooted, user1 will only be allowed to execute binary files that have been properly signed.

## C-083 — Windows 11 SE Overview
- Authors: Microsoft
- Year: 2024-10-10 (updated)
- Kind: documentation
- Address: https://learn.microsoft.com/en-us/education/windows/windows-11-se-overview
- Scope: OEM-delivered Windows 11 SE, Microsoft-maintained allowlist for native applications; web applications and PWAs enabled by default; additional native applications require Microsoft review.
- Quotation (§Application types, Win32 row; S3, S7):

> If users try to install or execute `Win32` applications that aren't allowed to run, they fail.

## C-084 — [PATCH 5/7] ima: Introduce appraise_exec_immutable policy
- Authors: Roberto Sassu
- Year: 2021-04-09
- Kind: technical patch/email
- Address: https://lkml.indiana.edu/hypermail/linux/kernel/2104.1/02459.html
- Scope: proposed Linux IMA extension requiring immutable metadata for executed files when enabled with appraise_exec_tcb through the kernel command line.
- Quotation (opening rationale; S3; source line break retained):

> This patch modifies the existing "appraise_exec_tcb" policy, by adding the
> appraise_type=meta_immutable requirement for executed files.

## C-085 — Windows 11 SE for Education settings list
- Authors: Microsoft
- Year: 2025-06-04 (updated)
- Kind: documentation
- Address: https://learn.microsoft.com/en-us/education/windows/windows-11-se-settings-list
- Scope: settings automatically configured in Windows 11 SE; the Administrative tools row appears among settings that cannot be changed.
- Quotation (§Settings that can't be changed, Administrative tools row; S3, S7):

> Administrative tools, such as the command prompt and Windows PowerShell, can't be opened. Windows PowerShell scripts deployed using Microsoft Intune can run.

## C-086

- Title: 架构概览
- Authors: 骑士姬 (`knightfemale`); nix-config contributors
- Year: 2026 (recovered revision committed 2026-10-07)
- Kind: documentation / architecture document
- Address: https://raw.githubusercontent.com/nix-config/nix-config/31bb725c83631862ba75a025a1b9c483ae4c803f/docs/architecture.md
- Scope: a Nix/NixOS configuration framework for whole hosts and Home Manager users; `opts.nix` declarations, modules, orchestration and generated `nixosConfigurations`/`homeConfigurations`.
- Quotation (§6 补充维度五：显式声明, 核心理念; S2): “要求所有可配置的行为都必须在 `opts.nix` 中明确声明。”

## C-087

- Title: Ansible идемпотентный. Алексей Соколов
- Authors: Alexey Sokolov (speaker); Habr user chemtech (transcript publisher)
- Year: 2018 talk; 2021 transcript
- Kind: talk transcript
- Address: https://habr.com/ru/articles/536340/
- Scope: Ansible playbooks and modules used for configuring systems and infrastructure.
- Quotation (section following “Про декларативную модель чуть подробней”; S1): “Общий смысл в том, что мы не делаем какой-то процесс, мы не выполняем какие-то команды, а мы хотим привести систему в желаемое состояние.”

## C-088

- Title: Resource Type: resources
- Authors: Puppet / Perforce
- Year: 2026 (page generated 2026-10-26; last published 2026-11-09)
- Kind: documentation
- Address: https://help.puppet.com/core/current/Content/PuppetCore/Markdown/resources.htm
- Scope: Puppet's `resources` metatype managing all resources of a selected resource type on a target system; the behavior is opt-in and has listed exceptions.
- Quotation (§resources / Attributes / purge; S2): “When set to `true`, this will delete any resource that is not specified in your configuration and is not autorequired by any managed resources.”

## C-089

- Title: Resources
- Authors: Puppet / Perforce
- Year: 2026 (last published 2026-11-19)
- Kind: documentation
- Address: https://help.puppet.com/core/current/content/puppetcore/lang_resources.htm
- Scope: Puppet catalogs and individual managed resources on target systems.
- Quotation (opening resource-model section, paragraph after catalog application steps; S2, S5): “If the catalog doesn't contain a particular resource, Puppet does nothing with whatever that resource described.”

## C-090

- Title: Whitelist helper function works for /etc but not for the home directory as mentioned in the wiki, Discussion #215
- Authors: saipavanc; CyberShadow (Vladimir Panteleev); Davi-S
- Year: 2024–2025
- Kind: technical discussion
- Address: https://github.com/CyberShadow/aconfmgr/discussions/215
- Scope: aconfmgr whole-machine filesystem capture; shipped ignore paths and configuration-level changes to the ignore list.
- Quotation (CyberShadow reply, 2024-12-19; S6): “`/home` is a default ignored path”
- Quotation (CyberShadow selected answer, 2024-12-19; S6): “add code to remove undesired elements to your configuration, or redefine the array entirely.”

## C-091 — Single Source of Truth in Network Automation White Paper
- Authors: Cisco
- Year: 2024 (updated August 19)
- Kind: white paper
- Address: https://www.cisco.com/c/en/us/solutions/collateral/executive-perspectives/technology-perspectives/ssot-nw-automation-wp.html
- Scope: network-device configuration and automation; intended configuration in Git/YAML, observed running configurations, and aggregated sources of network data.
- Quotation (§Git as Single Source of Truth for Cisco Network-as-Code, declarative paradigm; S1):

> describing what the automation must accomplish, rather than describing how to accomplish it

- Quotation (§Application of multiple Sources of Truth, legacy-network paragraph; S5):

> running configuration may not always represent the desired state

## C-092 — Security
- Authors: IncusOS contributors
- Year: 2026 (page last updated November 25)
- Kind: documentation
- Address: https://linuxcontainers.org/incus-os/docs/main/reference/system/security/
- Scope: IncusOS security configuration; array of main-drive encryption recovery keys, additional certificate authorities and TPM bindings.
- Quotation (§Configuration options / encryption_recovery_keys; S2):

> Any existing recovery key(s) not present in the array will be removed, and any new key(s) will be added.

## C-093 — Introduction to PyrixOS
- Authors: PacketFive Networks Limited / PyrixOS contributors
- Year: undated; accessed 2026-11-30
- Kind: documentation / design introduction
- Address: https://packetfive.com/pyrixos/docs/introduction/
- Scope: PyrixOS whole-system construction from PyBonsai descriptions, Lattice build/store management and generations. The page labels the project as design-stage.
- Quotation (opening paragraph; S2):

> the whole system is described in code

- Quotation (second paragraph; S3):

> Installing, upgrading and removing software means producing a new description and building it,

## C-094 — RFC 0004 · System Configuration
- Authors: PacketFive Networks Limited / PyrixOS contributors
- Year: undated draft; accessed 2026-11-30
- Kind: design document / RFC
- Address: https://packetfive.com/pyrixos/docs/rfc/0004-system-configuration/
- Scope: PyrixOS machine descriptions, generated configuration files and activation; managed-account deletion, retained unmanaged accounts, default root shell and store-path service definitions.
- Quotation (§10 Security considerations; S2, S7):

> A system pins every program it runs by store path,

- Quotation (§12 Resolved and deferred questions / Mutable users; S2):

> Removing every account not in the description is deferred to an option.

## C-095 — PyrixOS
- Authors: PacketFive Networks Limited / PyrixOS contributors
- Year: undated; accessed 2026-11-30
- Kind: project documentation
- Address: https://packetfive.com/pyrixos
- Scope: PyrixOS whole-machine descriptions and build/store model; landing page reports 0.2.0-alpha.1 prerelease images and implementation status.
- Quotation (§Whole-machine descriptions, images & multi-architecture boot; S2):

> a complete machine is a PyBonsai value returned by `machine(...)`.

- Quotation (§A declarative Linux distribution configured in hermetic Python, build/evaluation paragraph; S3):

> nothing is ever modified in place.

## C-096 — CCNA 200-301 Official Cert Guide, Volume 2, Second Edition
- Authors: Wendell Odom; Jason Gooley; David Hucaby
- Year: 2025 (copyright on Volume 2 title verso)
- Kind: book
- Address: https://builder.pearsonitcertification.com/Content/Product/CDD5B041-B01F-4782-8616-F72065F57B90/9780138221492_LogIn.pdf
- Scope: network-device configuration management; declarative automation model, drift reconciliation and centralized intended configuration. The publisher PDF combines both volumes; quotations here are from Volume 2.
- Quotation (printed p.648, Glossary / Declarative Model; S1; source line break retained):

> defines or declares the
> intended configuration,

- Quotation (printed p.648, Glossary / Declarative Model; S1; source line break retained):

> changes them if they drift away from the intended (declared)
> configuration.

- Quotation (printed p.556, Chapter 24 / Centralized Configuration Files and Version Control; S8):

> single source of truth

## C-097 — Hardening against malicious stateful data
- Authors: ChromiumOS authors
- Year: undated; accessed 2026-11-30
- Kind: design document
- Address: https://www.chromium.org/chromium-os/chromiumos-design-docs/hardening-against-malicious-stateful-data/
- Scope: ChromeOS verified binaries and mutable state consumed at boot; configuration data, persistent-exploit mitigations and path-specific filesystem policies.
- Quotation (§Motivation; S2, S3, S7):

> data dependencies of code running during boot pull unverified data from the stateful partition.

- Quotation (§Motivation, following sentence; S2):

> This may be configuration data, device state indicators, data caches etc.


# Round 4 — candidate texts

All addresses opened on 2026-11-30.

## C-098 — Immutable Infrastructure: Considerations for the Cloud and Distributed Systems
- Title: Immutable Infrastructure: Considerations for the Cloud and Distributed Systems
- Author: Josha Stella
- Year: 2016
- Kind: book/report
- Address: https://www.scribd.com/document/551680781/immutable-infrastructure
- Publisher metadata address: https://www.oreilly.com/library/view/immutable-infrastructure/9781492042471/
- Source form: primary book reproduced as text by Scribd; publisher page confirms author, publisher and March 2016 date.
- Scope: cloud infrastructure as a whole, including compute, network, storage and management services; Fugue unified infrastructure system with Ludwig declarations and Conductor runtime.
- Quotation (printed p.32, chapter 2, Immutable Infrastructure in a Unified System; S2):

> All aspects of infrastructure are defined and testable.

- Quotation (printed p.31, same section; S3):

> a runtime environment that enforces them

- Quotation (printed p.31, same section; S8):

> single source of truth—the state of the system

## C-099 — Configuration Reference
- Title: Configuration Reference
- Authors: LinuxKit project contributors
- Year: undated; accessed 2026-11-30
- Kind: documentation
- Address: https://raw.githubusercontent.com/linuxkit/linuxkit/master/docs/yaml.md
- Scope: YAML specification of built operating-system images and container volumes.
- Quotation (opening, lines7–9; S2, S7):

> All components
> are downloaded at build time to create an image. The image is self-contained and immutable,

## C-100 — getty.yml
- Title: getty.yml
- Authors: LinuxKit project contributors
- Year: undated; accessed 2026-11-30
- Kind: documented example configuration
- Address: https://raw.githubusercontent.com/linuxkit/linuxkit/master/examples/getty.yml
- Scope: operating-system image description adding a console login service and configuring its root password.
- Quotation (`services`, lines18–20 one-based; S6):

```yaml
    # to make insecure with passwordless root login, uncomment following lines
    #env:
    # - INSECURE=true
```

## C-101 — Architecture
- Title: Architecture
- Authors: LinuxKit project contributors
- Year: undated; accessed 2026-11-30
- Kind: design documentation
- Address: https://raw.githubusercontent.com/linuxkit/linuxkit/master/docs/architecture.md
- Scope: immutable OS image and dynamically executed workloads through a container orchestrator.
- Quotation (update/runtime paragraph, lines49–50 one-based; S3, S7):

> For running programs dynamically, a container
> orchestrator such as Docker or Kubernetes can be used;

## C-102 — RFC 0001 · PyrixOS Architecture
- Title: RFC 0001 · PyrixOS Architecture
- Authors: PacketFive Networks Limited / PyrixOS contributors
- Year: undated draft; accessed 2026-11-30
- Kind: design document / RFC
- Address: https://packetfive.com/pyrixos/docs/rfc/0001-pyrixos-architecture/
- Scope: system and per-user profiles, activation, build/store daemon and stack slots; settings distinct from build descriptions.
- Quotation (§13 opening; S2, S5):

> What a machine actually uses is decided by profiles.

- Quotation (§13.4; S3, S7):

> software built outside PyrixOS.

## C-103 — RFC 0006 · Architectures, Image Formats and Boot Loaders
- Title: RFC 0006 · Architectures, Image Formats and Boot Loaders
- Authors: PacketFive Networks Limited / PyrixOS contributors
- Year: undated draft; accessed 2026-11-30
- Kind: design document / RFC
- Address: https://packetfive.com/pyrixos/docs/rfc/0006-architectures-images-boot/
- Scope: system images derived from a system closure; formats, boot loaders and mutable live-image overlay.
- Quotation (§6 opening; S2):

> Every image is a derivation, built in the sandbox from a system's closure as in RFC 0005 section 8.

## C-104 — PyrixOS 0.2.0-alpha.1
- Title: PyrixOS 0.2.0-alpha.1
- Authors: PacketFive / release account weqaar
- Year: 2026-11-05
- Kind: release notes
- Address: https://github.com/PacketFive/PyrixOS/releases/tag/v0.2.0-alpha.1
- Primary alternate address: https://api.github.com/repos/PacketFive/PyrixOS/releases/tags/v0.2.0-alpha.1
- Scope: prerelease operating-system images, console root login, release-tested image formats and Lattice0.14.0.
- Quotation (opening paragraph; S3, S7):

> the disk, live and virtual machine images log root in on the console without a password.

## C-105 — Activation of a system (RFC 0004 section 8.1)
- Title: Activation of a system (RFC 0004 section 8.1)
- Authors: PacketFive/lattice contributors
- Year: undated current main; accessed 2026-11-30
- Kind: source documentation / implementation
- Address: https://raw.githubusercontent.com/PacketFive/lattice/main/src/system/activate.py
- Scope: system activation of managed /etc files, accounts, mounts and services.
- Quotation (module docstring, lines10–11 one-based; S2):

> Files the previous
>     system managed and this one does not are removed.

- Quotation (`file_systems`, line199 one-based; S5):

> is no longer described and stays mounted until the next boot

## C-106 — Users and groups of a system (RFC 0004 section 8.2)
- Title: Users and groups of a system (RFC 0004 section 8.2)
- Authors: PacketFive/lattice contributors
- Year: undated current main; accessed 2026-11-30
- Kind: source documentation / implementation
- Address: https://raw.githubusercontent.com/PacketFive/lattice/main/src/system/accounts.py
- Scope: system account activation; managed/unmanaged account boundaries and persistent files.
- Quotation (module docstring, lines8–9 one-based; S2):

> Accounts that activation did not create, such as the ones
>   systemd-sysusers adds, are kept as they are.

## C-107 — [PATCH 0/7] ima/evm: Small enhancements
- Title: [PATCH 0/7] ima/evm: Small enhancements
- Author: Roberto Sassu
- Year: 2021-04-09
- Kind: technical patch/email
- Address: https://lkml.indiana.edu/hypermail/linux/kernel/2104.1/02454.html
- Scope: proposed Linux IMA/EVM hard-coded policy additions for vendor-supplied executable files and metadata.
- Quotation (cover-letter description of patches 3–5; S3; original line break retained):

> Patch 3-5 add new hard-coded policies aiming at producing measurement or
> enforcing access to files that likely are provided by software vendors.

## C-108 — [PATCH 7/7] evm: Extend evm= with allow_metadata_writes and complete values
- Title: [PATCH 7/7] evm: Extend evm= with allow_metadata_writes and complete values
- Author: Roberto Sassu
- Year: 2021-04-09
- Kind: technical patch/email
- Address: https://lkml.indiana.edu/hypermail/linux/kernel/2104.1/02460.html
- Scope: proposed Linux EVM boot-parameter settings; complete takes effect when evm_load_x509 successfully loads the public key.
- Quotation (opening rationale, new evm= values; S3, S6; source spelling retained):

> allow_metadata_writes: permit metadata modificatons;
> complete: don't allow further changes of the EVM mode.

## C-109 — From Hardware to Artifact: Trusted Software Builds with Remote Attestation
- Title: From Hardware to Artifact: Trusted Software Builds with Remote Attestation
- Authors: Behnaz Hassanshahi; Rohan Kollambalath; Trong Nhan Mai; Jagannathan Raman; Ian Chin Wang
- Year: 2025
- Kind: paper, SCORED’25
- Address: https://labs.oracle.com/pls/apex/f?p=LABS%3A0%3A9200838414327%3AAPPLICATION_PROCESS%3DGETDOC_INLINE%3A%3A%3ADOC_ID%3A5100#page=1
- Scope: hardened Oracle Linux 9.5 build VM proof of concept using IMA, SELinux and remote attestation; temporary build files excluded from IMA policy.
- Quotation (PDF p.4, Table1, Application Level3 mitigation; S3, S7; source line break retained):

> IMA to ensure only signed binaries may run on
> the machine

- Quotation (PDF p.5, §3.2 Level2: Filesystem, excerpt; S3):

> IMA policies cannot be
> disabled without rebooting,

## C-110 — [PATCH v3 openEuler-23.09 23/46] ima: Add Documentation/security/IMA-digest-lists.txt
- Title: [PATCH v3 openEuler-23.09 23/46] ima: Add Documentation/security/IMA-digest-lists.txt
- Authors: Roberto Sassu (patch author); Zhou Shuiqing (2023 series posting)
- Year: 2023-08-31
- Kind: technical patch/email containing documentation
- Address: https://mailweb.openeuler.org/archives/list/kernel@openeuler.org/thread/D5UP7EVTW465JQQCWHVX7ID4LSN5LVQB/
- Scope: proposed openEuler-23.09 IMA Digest Lists extension; reference digests uploaded to kernel; appraisal requires explicit kernel-option selection.
- Quotation (patch23, INTRODUCTION, IMA-Appraise paragraph; S3; literal diff addition markers retained):

> grant/deny access to the files depending on whether the file digest is +found in the uploaded digest lists,

## C-111 — Enforcing SBOMs through the Linux kernel with eBPF and IMA
- Title: Enforcing SBOMs through the Linux kernel with eBPF and IMA
- Authors: Alex Crawford; Eugene Yakubovich; Rob Szumski
- Year: 2023
- Kind: paper, SCORED’23, pp.77–78; author's preprint
- Address: https://edgebit.io/pdf/Enforcing%20SBOMS%20through%20the%20Linux%20Kernel%20-%20PrePrint.pdf#page=1
- Scope: proposed application/container workload integrity enforcement with Linux IMA and eBPF; technical kernel prerequisites remain unimplemented in the described scheme, and handling unsigned files is configurable.
- Quotation (PDF p.2, §6 Conclusion; S4; source line breaks retained):

> Enforcing the integrity of an application workload through its
> SBOM allows security teams to use the SBOM as a representative
> of run-time state.

## C-112 — `outputs/nixos/default.nix` — user-account configuration
- Title: `outputs/nixos/default.nix` — user-account configuration
- Authors: 骑士姬 / nix-config contributors
- Year: 2026 (latest file modification at inspected revision: 2026-07-11; quoted comment introduction not dated)
- Kind: source documentation / configuration
- Address: https://raw.githubusercontent.com/nix-config/nix-config/31bb725c83631862ba75a025a1b9c483ae4c803f/outputs/nixos/default.nix
- Scope: generated NixOS host user accounts in nix-config; `users` block with `mutableUsers = false` and `users = usersBase`, built from declared opts.users.
- Quotation (users block, comment immediately above mutableUsers; S2): “# 设置 false 开启完全声明式管理”

## C-113 — Cisco Network Services Orchestrator (NSO): The Bridge to Automation
- Title: Cisco Network Services Orchestrator (NSO): The Bridge to Automation
- Authors: Cisco
- Year: undated; accessed 2026-11-30
- Kind: white paper
- Address: https://www.cisco.com/site/us/en/products/networking/software/crosswork-network-services-orchestrator/bridge-to-automation/index.html
- Scope: network-wide configuration datastore and YANG service/device models; the text also describes bidirectional synchronization of out-of-band device changes and polling for deviations.
- Quotation (§Building a better bridge / Normalization; S8):

> authoritative source of truth for both sides of the bridge as to what is actually occurring.

## C-114 — An Overview of the Singularity Project
- Title: An Overview of the Singularity Project
- Authors: Galen Hunt; James Larus; Martín Abadi; Mark Aiken; Paul Barham; Manuel Fähndrich; Chris Hawblitzel; Orion Hodson; Steven Levi; Nick Murphy; Bjarne Steensgaard; David Tarditi; Ted Wobber; Brian Zill
- Year: 2005 (October)
- Kind: technical report, Microsoft Research MSR-TR-2005-135
- Address: https://www.microsoft.com/en-us/research/wp-content/uploads/2005/10/tr-2005-135.pdf
- Metadata address: https://www.microsoft.com/en-us/research/publication/an-overview-of-the-singularity-project/
- Scope: Singularity operating system, application/system manifests and installer; installation updates the system manifest. The offline-analysis passage concerns the image and manifest; its next sentence describes a goal of answering hardware/boot/driver/application questions from hardware description and system manifest.
- Quotation (printed p.24, §5.2.3 Installation Time; S3, S7; source line break retained):

> To be
> run, a piece of code must be added to the system by the Singularity installer.

- Quotation (printed p.22, §5.2 Driver Configuration; S4; excerpt referring to the system image and manifest, source line break retained):

> enable off-line analysis of the
> system.

## C-115 — incus-osd/internal/backup/backup.go
- Title: incus-osd/internal/backup/backup.go
- Authors: IncusOS contributors
- Year: 2026 (file modified November 25)
- Kind: source documentation / implementation
- Address: https://github.com/lxc/incus-os/blob/fa4f060b20be36efd88ede33c86dc85f2acadc10/incus-osd/internal/backup/backup.go
- Scope: IncusOS OS backup and restore, including application-list reconciliation and locally preserved machine-specific recovery keys.
- Quotation (GetOSBackup, key-file loop comment; S2, S4):

> Skip backing up system-specific internal encryption recovery keys.

- Quotation (processNewState, application loop comment; S2):

> Uninstall any application that's not present in the new state.

## C-116 — incus-osd/internal/rest/api_system_security.go
- Title: incus-osd/internal/rest/api_system_security.go
- Authors: IncusOS contributors
- Year: 2026 (file modified November 25)
- Kind: source documentation / implementation
- Address: https://github.com/lxc/incus-os/blob/fa4f060b20be36efd88ede33c86dc85f2acadc10/incus-osd/internal/rest/api_system_security.go
- Scope: IncusOS API configuration of custom root-trust CA certificates; encryption keys and observed security state use separate fields.
- Quotation (PUT /1.0/system/security API comment; S2):

> Only certificates specified in the API call will be persisted.

## C-117 — incus-osd/internal/systemd/sysext.go
- Title: incus-osd/internal/systemd/sysext.go
- Authors: IncusOS contributors
- Year: 2026 revision accessed November 30
- Kind: source documentation / implementation
- Address: https://github.com/lxc/incus-os/blob/fa4f060b20be36efd88ede33c86dc85f2acadc10/incus-osd/internal/systemd/sysext.go
- Scope: IncusOS system-extension image verification before replacement, using kernel-trusted certificates and signed root hashes.
- Quotation (VerifyExtension function comment; S3, S7; source comment line break retained):

> that its certificate fingerprint matches one currently trusted by the kernel, and that the signature
> // can be verified by the trusted certificate.


# Round 5 — candidate texts

All addresses opened on 2026-11-30.

## C-118 — Immutable infrastructure: Networks
- Title: Immutable infrastructure: Networks
- Author: Drew Wright
- Year: 2015-04-17
- Kind: first-party technical essay
- Address: https://snyk.io/blog/immutable-inf-networks/
- Scope: Fugue-managed cloud networks and Ludwig compositions; Conductor checks every ten seconds and reverses manual AWS-console changes.
- Quotation (opening discussion, paragraph beginning “Fugue brings automation”; S2):

> If new rules find their way into your network that were not defined in the composition, Fugue will remove them.

## C-119 — Scalable Cloud Ops with Fugue: Declare, Deploy, and Automate the Cloud
- Title: Scalable Cloud Ops with Fugue: Declare, Deploy, and Automate the Cloud
- Authors: Josha Stella and the Fugue team
- Year: 2017 (P1.0, July)
- Kind: book, publisher introduction extract
- Address: https://media.pragprog.com/titles/fugue/intro.pdf
- Scope: cloud infrastructure managed by Fugue, Ludwig compositions and continuous enforcement; updates can replace or modify resources according to resource properties.
- Quotation (printed p.vi, The Cloud Is the Computer; Fugue Is the Operating System; S2, S4):

> accurate, real-time code representations of your infrastructure.

- Quotation (printed p.vi, Who Should Read This Book?; S3):

> enforces the declared state of your infrastructure.

## C-120 — Regeneration and generational mutation for security and fidelity in software defined networks
- Title: Regeneration and generational mutation for security and fidelity in software defined networks
- Author: Josha Stella (inventor); Fugue Inc. (assignee)
- Year: 2018-02-01 publication; 2016-07-27 priority
- Kind: patent application WO2018022901A1
- Address: https://patents.google.com/patent/WO2018022901A1/en
- Scope: proposed cloud-OS-managed software-defined networks and compute resources; optional administrative-access removal in automated regenerative infrastructure.
- Quotation (§0131, Isolation; S3):

> human access to administrative functions of the resources may be removed

- Quotation (§0132, Isolation; S3):

> SDN's may not need most or all administrative functions

## C-121 — System and method for building, optimizing, and enforcing infrastructure on a cloud based computing environment
- Title: System and method for building, optimizing, and enforcing infrastructure on a cloud based computing environment
- Authors: Josha Stella; Dominic Zippilli; Emily Dresner-Thornber; Denison Wright; Wayne Crissman; Matthew Brinkman; Nathan McCourtney; Alexander E. Schoof; Daniel Kerrigan; Jared Tobin; Jasper Van der Jeugt; Maciej Wos; Christopher Kaminski; Tyler Drombosky (inventors); Fugue Inc. (original assignee)
- Year: 2017-04-06 publication; priority2015-10-05
- Kind: patent application US20170099191A1
- Address: https://patents.google.com/patent/US20170099191A1/en
- Scope: cloud environment OS compiling user declarations, completing omissions through modules/external systems, querying runtime status at predetermined intervals and correcting differences.
- Quotation (Detailed Description, paragraph [0025], Figure2 step202 discussion; S2):

> a user can define each and every component of the computer infrastructure.

- Quotation (Detailed Description, paragraph [0041], Figure5 process-manager status check; S5):

> the user's infrastructure specification does not match infrastructure present on the cloud.

## C-122 — Sealing OS Processes to Improve Dependability and Security
- Title: Sealing OS Processes to Improve Dependability and Security
- Authors: Galen Hunt; Mark Aiken; Paul Barham; Manuel Fähndrich; Chris Hawblitzel; Orion Hodson; James Larus; Steven Levi; Nick Murphy; Bjarne Steensgaard; David Tarditi; Ted Wobber; Brian Zill
- Year: 2006
- Kind: technical report, MSR-TR-2006-51 (draft)
- Address: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-2006-51.pdf
- Scope: Singularity OS process architecture; process manifests enumerate executable code and processes remain sealed after starting. Generated code can run in a new process image, and interpreters are permitted. Kernel trusted base is separately discussed.
- Quotation (printed p.7, §3.1.4 Processes; S2, S3, S7; source line break retained):

> All code within a Singularity
> process must be listed in the process manifest.

- Quotation (printed p.4, §2.3.2 Dynamic Code Generation; S3, S7; source line break retained):

> interpreters
> for any language can still be written

## C-123 — Authorizing Applications in Singularity
- Title: Authorizing Applications in Singularity
- Authors: Ted Wobber; Aydan Yumerefendi; Martín Abadi; Andrew Birrell; Daniel R. Simon
- Year: 2007
- Kind: paper, EuroSys2007
- Address: https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/eurosys2007_security.pdf
- Scope: implemented Singularity authorization model and unfinished publisher/manifest certification support; application manifests identify code and privileges.
- Quotation (PDF p.9, §4.4 Limitations; S3, S7; source line breaks retained):

> we have yet to
> implement manifest signatures and to integrate the code signature
> support that .NET provides in other contexts.

## C-124 — The Vesta Approach to Software Configuration Management
- Title: The Vesta Approach to Software Configuration Management
- Authors: Allan Heydon; Roy Levin; Timothy Mann; Yuan Yu
- Year: 2001 (March 9)
- Kind: technical report, Compaq SRC Research Report168
- Address: https://www.tim-mann.org/papers/SRC-RR-168.pdf
- Scope: software build tool and versioned build-environment descriptions; footnote2 qualifies coverage of underlying operating-system dependencies.
- Quotation (printed p.6, §3 The Vesta Approach, complete-description foundation; S2):

> that the descriptions name all elements contributing to a build.

## C-125 — Understanding Trust Relationships in Cloud-Based Confidential Computing
- Title: Understanding Trust Relationships in Cloud-Based Confidential Computing
- Authors: Gianluca Scopelliti; Christoph Baumann; Jan Tobias Mühlberg
- Year: 2024
- Kind: paper, EuroS&P Workshops / SysTEX
- Address: https://systex24.github.io/papers/systex24-final21.pdf#page=1
- Scope: confidential virtual-machine attestation hierarchy; guest-side runtime security policies described as options after fully measured boot, under the guest owner's control.
- Quotation (§4.2 Attestation Levels, AL4 paragraph; S3; source line breaks and line-end hyphen retained):

> the deployed software may employ security policies to
> sanitize untrusted inputs or prevent the loading of addi-
> tional, untrusted software.

## C-126 — Logical Attestation: An Authorization Architecture for Trustworthy Computing
- Title: Logical Attestation: An Authorization Architecture for Trustworthy Computing
- Authors: Emin Gün Sirer; Willem de Bruijn; Patrick Reynolds; Alan Shieh; Kevin Walsh; Dan Williams; Fred B. Schneider
- Year: 2011
- Kind: paper, SOSP, pp.249–264
- Address: https://www.cs.cornell.edu/fbs/publications/nexusSOSP.pdf
- Scope: Nexus operating-system authorization through per-resource goal formulas and credentials. Footnote2 describes policies that exclude every principal from a resource and kernel modification to add a superuser; §2.6 supplies an object/resource-manager policy when no explicit formula has been set.
- Quotation (printed p.250, §2.1 Logic Labels and NAL; S3):

> Logical attestation bases all authorization decisions on labels.

- Quotation (printed p.252, §2.5 Goal Formulas, footnote2; S3; source line break retained):

> This
> feature is the inevitable consequence of the lack of a superuser.

## C-127 — ExtremeCloud Orchestrator v3.7.0 CLI Administration Guide
- Title: ExtremeCloud Orchestrator v3.7.0 CLI Administration Guide: CLI Configuration, Management, and Troubleshooting
- Authors: Extreme Networks
- Year: 2025 (May; document 9038998-00 Rev AB)
- Kind: documentation
- Address: https://documentation.extremenetworks.com/ExtremeCloud%20Orchestrator%20v3.7.0%20CLI%20Administration%20Guide/ExtremeCloud_Orchestrator_3_7_0_CLI_Administration_Guide.pdf
- Scope: network fabric and SLX-device configuration managed by XCO; periodic discovery, out-of-band changes, drift reconciliation and CLI correction of conflicting device configuration are documented in the following sections.
- Quotation (printed p.62, Data Consistency / Overview; S8):

> Single Source of Truth (SSOT) for fabric configuration.

- Quotation (printed p.62, Data Consistency / Limitations; S3):

> You cannot use the SLX CLI to configure the entities that are managed by XCO.

## C-128 — What is NICo?
- Title: What is NICo?
- Authors: NVIDIA / Infra Controller contributors
- Year: undated current documentation; accessed 2026-11-30
- Kind: documentation
- Address: https://docs.nvidia.com/infra-controller/documentation/overview/what-is-nico
- Scope: bare-metal host lifecycle and DPU/network management control plane; an API service owns the management database, DPU agents poll desired configuration and report observed state, and tenant operating systems and workloads are managed above this layer.
- Quotation (Architecture overview / NICo Components / API Service bullet; S8):

> API Service (NICo Core) — the central control plane and single source of truth.

## C-129 — Engines, Puppets, Promises: The Figurations of Configuration Management
- Title: Engines, Puppets, Promises: The Figurations of Configuration Management
- Authors: Matt Spencer
- Year: 2022
- Kind: book chapter, Figure: Concept and Method, pp.105–125
- Address: https://wrap.warwick.ac.uk/id/eprint/170727/1/WRAP-engines-puppets-promises-figurations-configuration-management-Spencer-2022.pdf
- Scope: historical and conceptual account of configuration management; CFEngine declarative policies, autonomous agents, observed computer states and convergent repair.
- Quotation (printed p.109, Figuring Configuration Management; S1; source line break retained):

> The desired configuration is stated in a
> special syntax, without stipulating what to do


# Round 6 — candidate texts

All addresses opened on 2026-11-30.

## C-130 — System and method for providing and executing a domain-specific language for cloud services infrastructure
- Title: System and method for providing and executing a domain-specific language for cloud services infrastructure
- Authors: Josha Stella; Dominic Zippilli; Alex Schoof; Jared Tobin; Jasper Van der Jeugt; Maciej Wos; Christopher Kaminski; Tyler Drombosky; Timothy Wilson; Jonathan Sabo (inventors); Fugue Inc. (original assignee)
- Year: 2019-06-04 publication; priority 2014-11-13
- Kind: patent US10310828B2
- Address: https://patents.google.com/patent/US10310828B2/en
- Scope: cloud-infrastructure DSL, runtime state service and interpreter; resource-table omissions filled by planning modules; manual cloud-interface changes may be reverted.
- Quotation (Detailed Description, paragraph 0069, discussion of Figure3; S5):

> implemented infrastructure can be compared against the user's originally declared instance of the computing infrastructure

## C-131 — System and method for replacing software components with corresponding known-good software components without regard to whether the software components have been compromised or potentially compromised
- Title: System and method for replacing software components with corresponding known-good software components without regard to whether the software components have been compromised or potentially compromised
- Authors: Josha Stella; Dominic Zippilli; Matthew Brinkman (inventors); Lume Systems Inc. (original assignee)
- Year: 2014-02-20 publication; priority 2012-08-18
- Kind: patent application US20140053274A1
- Address: https://patents.google.com/patent/US20140053274A1/en
- Scope: regenerating virtual machines, processes or code from repository components; optional sealing disables selected administrative interfaces/commands, while subcomponents necessary for operation can remain.
- Quotation (Detailed Description, paragraph 0029; S3):

> rendering the sub-component inaccessible (including inaccessible by the system administrators and others).

## C-132 — The Application Manifest
- Title: The Application Manifest
- Authors: Microsoft Research Singularity team; individual author not stated
- Year: original drafting date unstated; PDF generation metadata 2008-03-04 UTC
- Kind: design documentation, Singularity Design Note12
- Address: https://raw.githubusercontent.com/dz333n/Singularity-OS/f02ee02e0c0ccb1449ffd4bc32fb281072c36194/docs/Design%20Notes/SDN12%20The%20Application%20Manifest.pdf
- Scope: Singularity application manifest and proposed resource enforcement; intermediate manifest implementation. Section4.1.2 states that the system currently lacks an installer; §4.2.4 describes the signature tree as empty.
- Quotation (printed p.4, §2.2 Dependencies; S3, S7):

> The operating system will enforce manifest declared resource access.

## C-133 — Security Model
- Title: Security Model
- Authors: Microsoft Research Singularity team; individual author not stated
- Year: original drafting date unstated; PDF generation metadata 2008-03-04 UTC
- Kind: design documentation, Singularity Design Note9, filename SDN9a Updated Security Model
- Address: https://raw.githubusercontent.com/dz333n/Singularity-OS/f02ee02e0c0ccb1449ffd4bc32fb281072c36194/docs/Design%20Notes/SDN9a%20Updated%20Security%20Model.pdf
- Scope: Singularity native application manifests, system configuration and local trust hierarchy, with local configuration as the root of that trust hierarchy. The document excludes non-native VM applications, leaves dynamic-data representation unsettled, and labels installer implementation future work.
- Quotation (printed p.2, §2 Overview, fixed-code bullet; S2, S3, S7):

> All application code is declared by precise manifests.

- Quotation (printed p.2, §2 Overview, following sentence; S2, S3, S7):

> All manifests are in turn declared within a system configuration

- Quotation (printed p.6, §4.1 Trust Hierarchy; S8):

> authority of the local running system.

## C-134 — Binder.sg
- Title: Binder.sg
- Authors: Microsoft Research Singularity team
- Year: original file date unstated; RDK2.0 mirror revision accessed2026-11-30
- Kind: source documentation / implementation
- Address: https://raw.githubusercontent.com/dz333n/Singularity-OS/f02ee02e0c0ccb1449ffd4bc32fb281072c36194/base/Kernel/Singularity.Loader/Binder.sg
- Scope: Singularity kernel binder. LoadImage requires an application manifest; the distinct LoadRawImage method reads an executable image directly. Caller reachability, user permissions and shipped build defaults were not inspected.
- Quotation (line385, comment immediately before LoadRawImage; S3, S7):

> currently skips loading manifest, etc.

## C-135 — The CloudProxy Tao for Trusted Computing
- Title: The CloudProxy Tao for Trusted Computing
- Authors: John L. Manferdelli; Tom Roeder; Fred B. Schneider
- Year: 2013 (July19)
- Kind: technical report, UCB/EECS-2013-135
- Address: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2013/Archive/EECS-2013-135.pdf
- Scope: CloudProxy's TrOS, a modified Linux operating system whose programs and data are supplied in measured initramfs, retained as the system disk. Postboot-mounted filesystems provide untrusted storage. Dynamic kernel module loading is disabled.
- Quotation (printed p.6, §4 CloudProxy, postboot-filesystem paragraph; S3, S7):

> TrOS will not execute any programs, especially suid programs, from these untrusted file systems.

## C-136 — Trustworthy confidential virtual machines for the masses
- Title: Trustworthy confidential virtual machines for the masses
- Authors: Anna Galanou; Khushboo Bindlish; Luca Preibsch; Yvonne-Anne Pignolet; Christof Fetzer; Rüdiger Kapitza
- Year: 2023
- Kind: paper, Middleware2023
- Address: https://internetcomputer.org/whitepapers/Trustworthy%20confidential%20virtual%20machines%20for%20the%20masses.pdf
- Scope: Revelio confidential Linux VM prototype and reproducible image; network access restrictions and integrity-protected root filesystem imposed during image construction; persistent application data separately encrypted.
- Quotation (PDF p.6, §3.4.2 Robust configuration to ensure system’s integrity during runtime; S3, S7; source line break retained):

> no outside attacker or authorised
> personnel can access the VM after booting

- Quotation (PDF p.6, same section; S3, S7):

> read-only root filesystem and rendering it integrity protected.

## C-137 — Security benefits and threat model
- Title: Security benefits and threat model
- Authors: Edgeless Systems
- Year: undated; current Constellation2.24 documentation accessed2026-11-30
- Kind: documentation
- Address: https://docs.edgeless.systems/constellation/overview/security-benefits
- Scope: confidential Kubernetes nodes and future customer-container execution policies; cloud infrastructure excluded from trusted computing base while Kubernetes remains trusted.
- Quotation (§Supply chain attacks; S3, S7):

> In the future, Constellation will extend this feature to customer workloads.

- Quotation (§Supply chain attacks, following sentence; S3, S7):

> precisely define which containers can run in a given deployment.

## C-138 — Parma: Confidential Containers via Attested Execution Policies
- Title: Parma: Confidential Containers via Attested Execution Policies
- Authors: Matthew A. Johnson; Stavros Volos; Ken Gordon; Sean T. Allen; Christoph M. Wintersteiger; Sylvan Clebsch; John Starks; Manuel Costa
- Year: 2023 (arXiv v3, March7)
- Kind: paper
- Address: https://arxiv.org/html/2302.03976
- Scope: confidential container group inside a Linux utility VM; measured VM/guest agent plus customer-authored Rego policy controlling host-requested guest actions, including process execution in the utility VM and in containers; guest OS remains trusted, and writable scratch storage exists. The transition set is the guest-agent actions in Table1.
- Quotation (§3.4 Execution Policy, Induction; S3):

> All possible transitions are described by the execution policy.

- Quotation (§1 Introduction, Contributions; S3, S7):

> only the actions the user has explicitly expressed are allowed to take place

## C-139 — Extreme SLX-OS Management Configuration Guide, 20.7.2
- Title: Extreme SLX-OS Management Configuration Guide, 20.7.2
- Authors: Extreme Networks
- Year: 2025 (September15 page date; document9039354-00 Rev AB)
- Kind: documentation
- Address: https://documentation.extremenetworks.com/Extreme%20SLX-OS%2020.7.2%20Management%20Configuration%20Guide/DatacenterNetworking/SLX-OS/20.7.2/extreme_slx_os_management_configuration_guide/configuration_files_slxc.shtml
- Additional section: https://documentation.extremenetworks.com/Extreme%20SLX-OS%2020.7.2%20Management%20Configuration%20Guide/DatacenterNetworking/SLX-OS/20.7.2/extreme_slx_os_management_configuration_guide/escalating_linux_permissions_to_root_slxc.shtml
- Scope: network-device running/startup configuration and SLXVM Linux shell; the guide documents password-protected escalation from admin to root and independent TPVM guest storage.
- Quotation (Configuration Files / Running Configuration Files; S2, S5):

> The configuration currently effective on the device is referred to as the running configuration.

- Quotation (Escalating Linux permissions to root, step4; S3):

> Enter Linux commands and run scripts as needed.

## C-140 — The Cisco Application Policy Infrastructure Controller
- Title: The Cisco Application Policy Infrastructure Controller
- Authors: Cisco
- Year: not stated in the reproduced paper; accessed2026-11-30
- Kind: white paper
- Address: https://www.scribd.com/document/283128180/Cisco-Application-Centroc-Infrastructure-White-Paper
- Source form: Cisco primary paper reproduced within a multi-paper compilation uploaded by Gopi Satya; compilation title is Cisco Application Centroc Infrastructure - White Paper.
- Scope: ACI network fabric and its logical/concrete administrative and operational models; configuration deployment is asynchronous, policy elements correct drift, and a separate observer collects operational state.
- Quotation (A Model-Based Controller Implemented with Promise Theory, opening sentence; S2):

> complete representation of the administrative and operational state

## C-141 — Network Programmability with Cisco Application Centric Infrastructure
- Title: Network Programmability with Cisco Application Centric Infrastructure
- Authors: Cisco
- Year: not stated in the reproduced paper; accessed2026-11-30
- Kind: white paper
- Address: https://www.scribd.com/document/283128180/Cisco-Application-Centroc-Infrastructure-White-Paper
- Source form: primary Cisco paper within the compilation identified in C-140.
- Scope: ACI fabric treated as one system; object model and REST interfaces expose configuration and runtime state of its hardware/software components. The paper describes desired-state changes implemented by autonomous objects, which return faults.
- Quotation (Cisco ACI Programmability with OBJECT -Oriented Data Model and REST APIs; S2; source line break retained):

> complete configuration and runtime state of every single
> software and hardware component in entire infrastructure.
