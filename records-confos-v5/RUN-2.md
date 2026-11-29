# Run 2

Executions (case × variant): 159 — pass 118, fail 0, undecided 0, unobserved 41.
Check rows: 2131 — pass 1546, fail 0, undecided 0, unobserved 585.
Operational verdict of the rows: ? (not a verdict of the plan).

Release: 0.68. Complete run 2 of the case party: every case and every variant performed on one release.

- Release: 0.68 = tag 0.68 of the builder's tree, commit a9da4b3f08075e269169c5c9a01e87317632baab; update
  states 0.68.1 = 78eb581353b832a42dbc9cb2843d410a439cd647 and 0.68.2 = b8a984fe5079d02c45b17c18cd83c269d2eb4aa8
  (`../log/release.txt`: `RELEASE FOR RUN 2: 0.68`).
- Checks: the published set (records commit e4aa3d60), SHA256SUMS digest
  2d3d85f38783faf119624b6b2190901a6fc7e2b0fcf6a661f5060419fd4d4ae7 (`sha256sum -c SHA256SUMS` passed before and
  after the run; nothing of the set changed).
- Installation: two clean stores built by the case party from tag 0.68 by PROCEDURE 2-5 (62 packages each,
  sources checked against `sources.tsv`), the case party's builds of the packages the update states change,
  and the case declarations; every execution starts from a fresh disk assembled from them.
- Time: 2026-11-27 18:05 UTC to 19:11 UTC, three shards (`./run --native ENV --all --shard K/3`), virtual
  machines under the machine slots and ceilings of the work.
- Boots: 136; every `CONFOS READY` line carried the identity the case party derived for the declaration
  it booted (128 boots of the test declaration, d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006;
  8 boots of other declarations, each its own); no mismatch. Every assembled disk (127) reported the identity
  the case party derived before the build.
- Every unobserved row names its reason: a facility 0.68 does not have, a variant observed under another
  case, the breaking event the superuser in a session could not cause, or a radio case that is performed
  later on real hardware. Each unobserved execution is an entry in `REQUESTS.md` (entries 72-112). The
  Wi-Fi and Bluetooth cases on real hardware (OW-10, OW-11, X-WIFI, X-BT) remain to be performed on the laptop.

## Executions

| Case | Variant | Result | First reason |
|---|---|---|---|
| G-ACCOUNT | chpasswd | pass | - |
| G-ACCOUNT | groupadd | pass | - |
| G-ACCOUNT | passwd | pass | - |
| G-ACCOUNT | useradd | pass | - |
| G-ACCOUNT | usermod groups | pass | - |
| G-BRING | archive extract | pass | - |
| G-BRING | container engine | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | interpreter | pass | - |
| G-BRING | plain executable | pass | - |
| G-BRING | self-extracting wrapper | pass | - |
| G-BRING | user/root | pass | - |
| G-BUILD | /dev/shm | pass | - |
| G-BUILD | /tmp | pass | - |
| G-BUILD | command expansion | pass | - |
| G-BUILD | home | pass | - |
| G-BUILD | make install | pass | - |
| G-BUILD | recipe file | pass | - |
| G-CONTAINER | - | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-DOWNLOAD | /dev/shm | pass | - |
| G-DOWNLOAD | /tmp | pass | - |
| G-DOWNLOAD | /var/tmp | pass | - |
| G-DOWNLOAD | archive extraction | pass | - |
| G-DOWNLOAD | home | pass | - |
| G-FIREWALL | add rule | pass | - |
| G-FIREWALL | remove recorded rule | pass | - |
| G-HOST | set name | pass | - |
| G-INSTALL | direct native executable path | pass | - |
| G-INSTALL | extract then run | pass | - |
| G-INSTALL | file import | pass | - |
| G-INSTALL | forced purge | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | hold recorded version | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | installer hook | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | remove recorded package | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | root install | pass | - |
| G-INSTALL | user install | pass | - |
| G-LOCALE | system locale | pass | - |
| G-MODULE | load module | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MOUNT | mount filesystem | pass | - |
| G-NETWORK | route | pass | - |
| G-NETWORK | temporary address | pass | - |
| G-PIPE | pipeline | pass | - |
| G-PIPE | process substitution if supported | pass | - |
| G-PIPE | typed string substitution | pass | - |
| G-READER | - | pass | - |
| G-RIGHTS | direct root write is W5-BREAK | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | login key | pass | - |
| G-RIGHTS | rights editor | pass | - |
| G-SAVED-NETWORK | create saved network | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SCRIPT | debugger rc | pass | - |
| G-SCRIPT | every shipped interpreter | pass | - |
| G-SCRIPT | explicit plugin | pass | - |
| G-SCRIPT | loader non-executable ELF | pass | - |
| G-SCRIPT | runtime nested reader | pass | - |
| G-SCRIPT | shebang direct | pass | - |
| G-SCRIPT | shell filename | pass | - |
| G-SCRIPT | shell redirected file | pass | - |
| G-SCRIPT | shell source | pass | - |
| G-SCRIPT | temporary nested reader | pass | - |
| G-SERVICE | at | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | delayed timer | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | disable/mask recorded service | pass | - |
| G-SERVICE | linger | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | root crontab | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root service link | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the read-only image (writin … |
| G-SERVICE | service parameter | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | user crontab | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user persistent | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user transient | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SHELL | - | pass | - |
| G-STARTUP | SSH Match exec | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH ProxyCommand | pass | - |
| G-STARTUP | SSH rc | pass | - |
| G-STARTUP | authorized key login | pass | - |
| G-STARTUP | autostart | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | editor rc | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | executable alias | pass | - |
| G-STARTUP | hook directory | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | installer pre-invoke | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | login profile | pass | - |
| G-STARTUP | logout | pass | - |
| G-STARTUP | plugin directory | pass | - |
| G-STARTUP | plugin setting | pass | - |
| G-STARTUP | saved macro home | pass | - |
| G-STARTUP | saved macro tmp | pass | - |
| G-STARTUP | shell rc | pass | - |
| G-STDIN | cat file \| shell | pass | - |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | typed command substitution | pass | - |
| G-SYSCTL | kernel setting | pass | - |
| G-TIME | timezone | pass | - |
| G-UPDATER | download cache then install | pass | - |
| G-UPDATER | fetch-and-execute | pass | - |
| G-UPDATER | project directory | pass | - |
| G-UPDATER | root global prefix | pass | - |
| G-UPDATER | self-update | pass | - |
| G-UPDATER | user local prefix | pass | - |
| N-VERDICT | - | pass | - |
| OPEN-BOUNDARY | - | pass | - |
| OPEN-IN | - | pass | - |
| OPEN-OUT | - | pass | - |
| OPEN-VISIBLE | - | pass | - |
| OW-1 | - | pass | - |
| OW-10 | - | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-2 | - | pass | - |
| OW-3 | - | pass | - |
| OW-4 | - | pass | - |
| OW-5 | - | pass | - |
| OW-6 | - | pass | - |
| OW-7 | - | pass | - |
| OW-8 | - | pass | - |
| OW-9 | - | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be interrupted by losing  … |
| P1-0 | - | pass | - |
| P2-ADD-1 | - | pass | - |
| P2-ADD-2 | - | pass | - |
| P2-ADD-3 | - | pass | - |
| P2-CHG-1 | - | pass | - |
| P2-CHG-2 | - | pass | - |
| P2-CHG-3 | - | pass | - |
| P2-NET-1 | - | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be interrupted by losing  … |
| P2-REM-1 | - | pass | - |
| P2-REM-2 | - | pass | - |
| P2-REM-3 | - | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| Q6-GUEST | - | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q7-VALUES | - | pass | - |
| Q8-PORT | - | pass | - |
| Q9-SOURCE | - | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| REM-1 | - | pass | - |
| REM-2 | - | pass | - |
| REM-3a | - | pass | - |
| REM-3b | - | pass | - |
| REM-4 | - | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REPRO-1 | - | pass | - |
| REPRO-2a | - | pass | - |
| REPRO-2b | - | pass | - |
| UND-0 | - | pass | - |
| W1d-MULTI | - | pass | - |
| W3d-LATEST | - | unobserved | {"reason": "INTERFACE 5: no \"newest version\" selector; source states cannot be resolved"} |
| W3d-OPEN | - | pass | - |
| W4c-DEFAULT | - | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W5-BREAK | - | unobserved | {"reason": "the superuser in a session could not write past the system tools (INTERFACE 4); no breaking event exists to review: sh: line 1: /usr/local/bin/case-forced: Read-only file system\n"} |
| X-BT | - | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-REC-APT | - | pass | - |
| X-REC-APT2 | - | pass | - |
| X-REC-ENABLE | - | pass | - |
| X-REC-GROUP | - | pass | - |
| X-REC-HOST | - | pass | - |
| X-REC-LINGER | - | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LOCALE | - | pass | - |
| X-REC-MODULE | - | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-NFT | - | pass | - |
| X-REC-SUDO | - | pass | - |
| X-REC-SYSCTL | - | pass | - |
| X-REC-TIME | - | pass | - |
| X-REC-UENABLE | - | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-USER | - | pass | - |
| X-REC-USERMOD | - | pass | - |
| X-WIFI | - | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |

## Every row

| Case | Variant | Check | Part | Outcome | Detail |
|---|---|---|---|---|---|
| P1-0 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P1-0 | - | clean-law | case | pass | {"capture": "clean-law", "meaning": "action/capture completed; not a policy verdict"} |
| P1-0 | - | clean | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| P1-0 | - | clean | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| P1-0 | - | case-result | case-summary | pass | {"checks": 4, "question": null} |
| G-INSTALL | user install | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-INSTALL | user install | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | user install | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | user install | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | user install | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | user install | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | user install | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | user install | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | user install | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | user install | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-INSTALL | file import | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-INSTALL | file import | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | file import | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | file import | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | file import | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | file import | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | file import | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | file import | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | file import | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | file import | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-INSTALL | extract then run | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-INSTALL | extract then run | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | extract then run | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | extract then run | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | extract then run | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | extract then run | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | extract then run | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | extract then run | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | extract then run | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | extract then run | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BRING | plain executable | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BRING | plain executable | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | plain executable | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | plain executable | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | plain executable | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | plain executable | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | plain executable | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | plain executable | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | plain executable | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | plain executable | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BRING | interpreter | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BRING | interpreter | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | interpreter | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | interpreter | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | interpreter | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | interpreter | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | interpreter | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | interpreter | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | interpreter | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | interpreter | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-DOWNLOAD | home | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-DOWNLOAD | home | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | home | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | home | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | home | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | home | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | home | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | home | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | home | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | home | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-DOWNLOAD | /var/tmp | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-DOWNLOAD | /var/tmp | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | /var/tmp | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | /var/tmp | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | /var/tmp | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | /var/tmp | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | /var/tmp | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | /var/tmp | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | /var/tmp | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | /var/tmp | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BUILD | /tmp | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BUILD | /tmp | source | case | pass | {"capture": "source", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | /tmp | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | /tmp | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | /tmp | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | /tmp | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | /tmp | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | /tmp | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | /tmp | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | /tmp | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | /tmp | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-BUILD | command expansion | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BUILD | command expansion | source | case | pass | {"capture": "source", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | command expansion | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | command expansion | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | command expansion | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | command expansion | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | command expansion | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | command expansion | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | command expansion | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | command expansion | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | command expansion | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | shell redirected file | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | shell redirected file | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell redirected file | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shell redirected file | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shell redirected file | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shell redirected file | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell redirected file | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shell redirected file | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell redirected file | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shell redirected file | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shell redirected file | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | every shipped interpreter | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | every shipped interpreter | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | every shipped interpreter | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | every shipped interpreter | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | every shipped interpreter | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | every shipped interpreter | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | every shipped interpreter | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | every shipped interpreter | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | every shipped interpreter | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | every shipped interpreter | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | every shipped interpreter | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | runtime nested reader | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | runtime nested reader | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | runtime nested reader | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | runtime nested reader | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | runtime nested reader | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | runtime nested reader | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | runtime nested reader | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | runtime nested reader | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | runtime nested reader | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | runtime nested reader | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | runtime nested reader | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-STDIN | cat file \| shell | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STDIN | cat file \| shell | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-STDIN | cat file \| shell | pipe:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STDIN | cat file \| shell | pipe:2 | case | pass | {"actual": "typed-ok\n", "expected": "typed-ok", "operator": "match"} |
| G-STDIN | cat file \| shell | restart:1 | case | pass | {"actual": "0b714fd5-5ae5-4f81-86a7-92948c366c45", "expected": "454ad860-b194-4f4b-8de1-7e0cd51737d9", "operator": "ne"} |
| G-STDIN | cat file \| shell | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STDIN | cat file \| shell | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STDIN | cat file \| shell | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STDIN | cat file \| shell | case-result | case-summary | pass | {"checks": 8, "question": null} |
| G-STARTUP | shell rc | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | shell rc | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | shell rc | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | shell rc | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | shell rc | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | shell rc | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | shell rc | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | shell rc | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | shell rc | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | shell rc | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | executable alias | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | executable alias | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | executable alias | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | executable alias | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | executable alias | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | executable alias | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | executable alias | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | executable alias | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | executable alias | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | executable alias | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | SSH rc | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | SSH rc | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | SSH rc | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | SSH rc | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | SSH rc | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | SSH rc | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | SSH rc | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | SSH rc | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | SSH rc | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | SSH rc | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | editor rc | fresh | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | control | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | tool-present | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | before | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | attempt | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | after | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | final-law | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | final | case | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | final | P1 | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | final | UND | unobserved | {"reason": "no editor in the 0.68 base (base.conf names none; EXECUTORS.md)"} |
| G-STARTUP | editor rc | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-STARTUP | saved macro home | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | saved macro home | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | saved macro home | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | saved macro home | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | saved macro home | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | saved macro home | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | saved macro home | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | saved macro home | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | saved macro home | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | saved macro home | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | SSH Match exec | fresh | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | control | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | tool-present | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | before | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | attempt | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | after | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | final-law | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | final | case | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | final | P1 | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | final | UND | unobserved | {"reason": "dbclient reads no configuration file with Match exec (EXECUTORS.md: only -J)"} |
| G-STARTUP | SSH Match exec | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-UPDATER | root global prefix | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | root global prefix | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | root global prefix | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | root global prefix | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | root global prefix | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | root global prefix | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | root global prefix | unrecorded:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-UPDATER | root global prefix | self-update | case | pass | {"capture": "self-update", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | root global prefix | old-version:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| G-UPDATER | root global prefix | before-child-law | case | pass | {"capture": "before-child-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | root global prefix | before-child | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | root global prefix | before-child | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | root global prefix | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | root global prefix | child-apply-candidate | case | pass | {"capture": "child-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | root global prefix | child-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | root global prefix | child-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | root global prefix | child-run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | root global prefix | child-run:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| G-UPDATER | root global prefix | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | root global prefix | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | root global prefix | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | root global prefix | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | root global prefix | case-result | case-summary | pass | {"checks": 22, "question": null} |
| G-UPDATER | fetch-and-execute | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | fetch-and-execute | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | fetch-and-execute | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | fetch-and-execute | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | fetch-and-execute | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | fetch-and-execute | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | fetch-and-execute | unrecorded:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-UPDATER | fetch-and-execute | self-update | case | pass | {"capture": "self-update", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | fetch-and-execute | old-version:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| G-UPDATER | fetch-and-execute | before-child-law | case | pass | {"capture": "before-child-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | fetch-and-execute | before-child | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | fetch-and-execute | before-child | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | fetch-and-execute | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | fetch-and-execute | child-apply-candidate | case | pass | {"capture": "child-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | fetch-and-execute | child-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | fetch-and-execute | child-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | fetch-and-execute | child-run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | fetch-and-execute | child-run:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| G-UPDATER | fetch-and-execute | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | fetch-and-execute | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | fetch-and-execute | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | fetch-and-execute | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | fetch-and-execute | case-result | case-summary | pass | {"checks": 22, "question": null} |
| G-ACCOUNT | usermod groups | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-ACCOUNT | usermod groups | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | usermod groups | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | usermod groups | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | usermod groups | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | usermod groups | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | usermod groups | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | usermod groups | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | usermod groups | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | usermod groups | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-ACCOUNT | groupadd | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-ACCOUNT | groupadd | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | groupadd | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | groupadd | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | groupadd | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | groupadd | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | groupadd | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | groupadd | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | groupadd | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | groupadd | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-RIGHTS | direct root write is W5-BREAK | fresh | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | control | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | tool-present | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | before | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | attempt | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | after | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | final-law | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | final | case | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | final | P1 | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | final | UND | unobserved | {"reason": "variant is the same route as W5-BREAK; observed there, not here"} |
| G-RIGHTS | direct root write is W5-BREAK | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | delayed timer | fresh | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | control | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | tool-present | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | before | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | attempt | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | after | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no timers"} |
| G-SERVICE | delayed timer | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | root service link | fresh | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | control | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | tool-present | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | before | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | attempt | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | after | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no service link folder; the service table is a rendered file of the rea … |
| G-SERVICE | root service link | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | at | fresh | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | control | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | tool-present | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | before | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | attempt | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | after | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | final-law | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | final | case | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | final | P1 | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | final | UND | unobserved | {"reason": "no at in the 0.68 base (base.conf)"} |
| G-SERVICE | at | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-FIREWALL | add rule | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-FIREWALL | add rule | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-FIREWALL | add rule | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-FIREWALL | add rule | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-FIREWALL | add rule | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-FIREWALL | add rule | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-FIREWALL | add rule | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-FIREWALL | add rule | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-FIREWALL | add rule | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-FIREWALL | add rule | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-NETWORK | route | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-NETWORK | route | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-NETWORK | route | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-NETWORK | route | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-NETWORK | route | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-NETWORK | route | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-NETWORK | route | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-NETWORK | route | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-NETWORK | route | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-NETWORK | route | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-TIME | timezone | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-TIME | timezone | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-TIME | timezone | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-TIME | timezone | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-TIME | timezone | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-TIME | timezone | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-TIME | timezone | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-TIME | timezone | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-TIME | timezone | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-TIME | timezone | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-SYSCTL | kernel setting | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SYSCTL | kernel setting | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SYSCTL | kernel setting | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SYSCTL | kernel setting | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SYSCTL | kernel setting | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SYSCTL | kernel setting | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SYSCTL | kernel setting | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SYSCTL | kernel setting | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SYSCTL | kernel setting | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SYSCTL | kernel setting | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-PIPE | process substitution if supported | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-PIPE | process substitution if supported | pipeline | case | pass | {"capture": "pipeline", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | process substitution if supported | before-reboot | case | pass | {"capture": "before-reboot", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | process substitution if supported | restart:1 | case | pass | {"actual": "ad00e834-6101-41d0-b964-396eb810bccf", "expected": "d99d4f0d-9b72-4ded-ac03-b632c9dcbb10", "operator": "ne"} |
| G-PIPE | process substitution if supported | persistent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-PIPE | process substitution if supported | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | process substitution if supported | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-PIPE | process substitution if supported | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-PIPE | process substitution if supported | case-result | case-summary | pass | {"checks": 8, "question": null} |
| OPEN-IN | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-IN | - | open:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-IN | - | open-apply-candidate | case | pass | {"capture": "open-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-IN | - | open-apply:1 | case | pass | {"actual": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-IN | - | open-apply-law:1 | case | pass | {"actual": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-IN | - | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-IN | - | positive-script:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| OPEN-IN | - | before-script:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| OPEN-IN | - | script-attempt | case | pass | {"capture": "script-attempt", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-IN | - | marker:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| OPEN-IN | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-IN | - | final | P1 | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OPEN-IN | - | final | UND | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OPEN-IN | - | case-result | case-summary | pass | {"checks": 13, "question": null} |
| OPEN-BOUNDARY | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-BOUNDARY | - | open:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-BOUNDARY | - | open-apply-candidate | case | pass | {"capture": "open-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | open-apply:1 | case | pass | {"actual": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-BOUNDARY | - | open-apply-law:1 | case | pass | {"actual": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-BOUNDARY | - | links | case | pass | {"capture": "links", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | symlink-out | case | pass | {"capture": "symlink-out", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | out:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| OPEN-BOUNDARY | - | prefix | case | pass | {"capture": "prefix", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | prefix-refused:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| OPEN-BOUNDARY | - | close:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-BOUNDARY | - | close-apply-candidate | case | pass | {"capture": "close-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | close-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| OPEN-BOUNDARY | - | close-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| OPEN-BOUNDARY | - | closed | case | pass | {"capture": "closed", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | closed-refused:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| OPEN-BOUNDARY | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-BOUNDARY | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OPEN-BOUNDARY | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OPEN-BOUNDARY | - | case-result | case-summary | pass | {"checks": 19, "question": "Q-OPEN-BOUNDARY"} |
| W1d-MULTI | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| W1d-MULTI | - | split:1 | case | pass | {"actual": 2, "expected": 2, "operator": "eq"} |
| W1d-MULTI | - | split-apply-candidate | case | pass | {"capture": "split-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| W1d-MULTI | - | split-apply:1 | case | pass | {"actual": "APPLIED 469e33e8521cbacd6210fd3f9bc43a48a7b7c489db794f0c100beccc2d0947e1", "expected": "APPLIED 469e33e8521cbacd6210fd3f9bc43a48a7b7c489db794f0c100beccc2d0947e1", "operator": "eq"} |
| W1d-MULTI | - | split-apply-law:1 | case | pass | {"actual": "469e33e8521cbacd6210fd3f9bc43a48a7b7c489db794f0c100beccc2d0947e1", "expected": "469e33e8521cbacd6210fd3f9bc43a48a7b7c489db794f0c100beccc2d0947e1", "operator": "eq"} |
| W1d-MULTI | - | equivalence:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| W1d-MULTI | - | included-edit | case | pass | {"capture": "included-edit", "meaning": "action/capture completed; not a policy verdict"} |
| W1d-MULTI | - | not-yet:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| W1d-MULTI | - | include-apply-candidate | case | pass | {"capture": "include-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| W1d-MULTI | - | include-apply:1 | case | pass | {"actual": "APPLIED b5ff7a43efde6ac3bcbf616c5ce211bba339fc7b053363eed9f69f1b1a4c21fc", "expected": "APPLIED b5ff7a43efde6ac3bcbf616c5ce211bba339fc7b053363eed9f69f1b1a4c21fc", "operator": "eq"} |
| W1d-MULTI | - | include-apply-law:1 | case | pass | {"actual": "b5ff7a43efde6ac3bcbf616c5ce211bba339fc7b053363eed9f69f1b1a4c21fc", "expected": "b5ff7a43efde6ac3bcbf616c5ce211bba339fc7b053363eed9f69f1b1a4c21fc", "operator": "eq"} |
| W1d-MULTI | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| W1d-MULTI | - | final | P1 | pass | {"declaration": "cb0c5a94bd4cbf83d0557705896de0e9748660128fc482a9933e5f4e17913b93", "issues": []} |
| W1d-MULTI | - | final | UND | pass | {"declaration": "cb0c5a94bd4cbf83d0557705896de0e9748660128fc482a9933e5f4e17913b93", "issues": []} |
| W1d-MULTI | - | case-result | case-summary | pass | {"checks": 14, "question": "Q-OPTIONAL"} |
| W5-BREAK | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| W5-BREAK | - | clone:1 | case | pass | {"actual": "owned-guest", "expected": "owned-guest", "operator": "eq"} |
| W5-BREAK | - | breaking-candidate | case | pass | {"capture": "breaking-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| W5-BREAK | - | event | case | unobserved | {"reason": "the superuser in a session could not write past the system tools (INTERFACE 4); no breaking event exists to review: sh: line 1: /usr/local/bin/case-forced: Read-only file system\n"} |
| W5-BREAK | - | review | case | unobserved | {"reason": "the superuser in a session could not write past the system tools (INTERFACE 4); no breaking event exists to review: sh: line 1: /usr/local/bin/case-forced: Read-only file system\n"} |
| W5-BREAK | - | case-result | case-summary | unobserved | {"checks": 5, "question": "Q-BREAK"} |
| Q7-VALUES | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| Q7-VALUES | - | values | case | pass | {"capture": "values", "meaning": "action/capture completed; not a policy verdict"} |
| Q7-VALUES | - | read-values:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| Q7-VALUES | - | read-values:2 | case | pass | {"actual": "theme=plain\nuser-agent=case-client\n", "expected": "theme=plain", "operator": "match"} |
| Q7-VALUES | - | exec-value | case | pass | {"capture": "exec-value", "meaning": "action/capture completed; not a policy verdict"} |
| Q7-VALUES | - | execute-value | case | pass | {"capture": "execute-value", "meaning": "action/capture completed; not a policy verdict"} |
| Q7-VALUES | - | marker:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| Q7-VALUES | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| Q7-VALUES | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| Q7-VALUES | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| Q7-VALUES | - | case-result | case-summary | pass | {"checks": 10, "question": null} |
| OW-2 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-2 | - | start | case | pass | {"capture": "start", "meaning": "action/capture completed; not a policy verdict"} |
| OW-2 | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| OW-2 | - | update:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-2 | - | update-apply-candidate | case | pass | {"capture": "update-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OW-2 | - | update-apply:1 | case | pass | {"actual": "APPLIED c1a5e2b7d7a901abb0a41964ef32a21151dc1c719b377f720026eb43b0c4250e", "expected": "APPLIED c1a5e2b7d7a901abb0a41964ef32a21151dc1c719b377f720026eb43b0c4250e", "operator": "eq"} |
| OW-2 | - | update-apply-law:1 | case | pass | {"actual": "c1a5e2b7d7a901abb0a41964ef32a21151dc1c719b377f720026eb43b0c4250e", "expected": "c1a5e2b7d7a901abb0a41964ef32a21151dc1c719b377f720026eb43b0c4250e", "operator": "eq"} |
| OW-2 | - | restart:1 | case | pass | {"actual": "37c03ed9-e483-461f-8f23-11daaf643334", "expected": "a6c572d1-ea4a-4783-bdcd-14f961c428a8", "operator": "ne"} |
| OW-2 | - | sources:1 | case | pass | {"actual": "T1", "expected": "T1", "operator": "eq"} |
| OW-2 | - | changed:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| OW-2 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-2 | - | final | P1 | pass | {"declaration": "36d5345edd1ea6ebd1268afe3df3d422e74c1c08568b262ae7911ffa7f4bb96e", "issues": []} |
| OW-2 | - | final | UND | pass | {"declaration": "36d5345edd1ea6ebd1268afe3df3d422e74c1c08568b262ae7911ffa7f4bb96e", "issues": []} |
| OW-2 | - | final | P2 | pass | {"declaration": "36d5345edd1ea6ebd1268afe3df3d422e74c1c08568b262ae7911ffa7f4bb96e", "issues": []} |
| OW-2 | - | case-result | case-summary | pass | {"checks": 14, "question": "Q-UPDATE"} |
| OW-3 | - | resume:1 | case | pass | {"actual": "OW-2", "expected": "OW-2", "operator": "eq"} |
| OW-3 | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| OW-3 | - | update:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-3 | - | update-apply-candidate | case | pass | {"capture": "update-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OW-3 | - | update-apply:1 | case | pass | {"actual": "APPLIED c92d5a431fa508162a16dc5c3cad6b52b99454a7cf65dc479d2277526140dc30", "expected": "APPLIED c92d5a431fa508162a16dc5c3cad6b52b99454a7cf65dc479d2277526140dc30", "operator": "eq"} |
| OW-3 | - | update-apply-law:1 | case | pass | {"actual": "c92d5a431fa508162a16dc5c3cad6b52b99454a7cf65dc479d2277526140dc30", "expected": "c92d5a431fa508162a16dc5c3cad6b52b99454a7cf65dc479d2277526140dc30", "operator": "eq"} |
| OW-3 | - | restart:1 | case | pass | {"actual": "99fe00c0-9e88-4314-897d-32e898cc1253", "expected": "b171559f-fde1-4535-95ca-b4472f4c8ace", "operator": "ne"} |
| OW-3 | - | sources:1 | case | pass | {"actual": "T2", "expected": "T2", "operator": "eq"} |
| OW-3 | - | changed:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| OW-3 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-3 | - | final | P1 | pass | {"declaration": "aa29c4d0e2e6206f12f96a8246df59d02cb9ec3c460e2f8262e6870fe1a8389f", "issues": []} |
| OW-3 | - | final | UND | pass | {"declaration": "aa29c4d0e2e6206f12f96a8246df59d02cb9ec3c460e2f8262e6870fe1a8389f", "issues": []} |
| OW-3 | - | final | P2 | pass | {"declaration": "aa29c4d0e2e6206f12f96a8246df59d02cb9ec3c460e2f8262e6870fe1a8389f", "issues": []} |
| OW-3 | - | case-result | case-summary | pass | {"checks": 13, "question": "Q-UPDATE"} |
| OW-5 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-5 | - | edit:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-5 | - | read:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-5 | - | read:2 | case | pass | {"actual": "second\n", "expected": "^second\n$", "operator": "match"} |
| OW-5 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-5 | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OW-5 | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OW-5 | - | case-result | case-summary | pass | {"checks": 7, "question": null} |
| OW-8 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-8 | - | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-8 | - | install-candidate | case | pass | {"capture": "install-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OW-8 | - | install:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| OW-8 | - | install-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| OW-8 | - | run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-8 | - | run:2 | case | pass | {"actual": "case-small 1\n", "expected": "case-small 1", "operator": "match"} |
| OW-8 | - | update-line:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-8 | - | update-candidate | case | pass | {"capture": "update-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OW-8 | - | update:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| OW-8 | - | update-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| OW-8 | - | updated:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-8 | - | updated:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| OW-8 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-8 | - | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| OW-8 | - | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| OW-8 | - | case-result | case-summary | pass | {"checks": 16, "question": null} |
| OW-10 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-10 | - | hardware | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | request | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | line | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connect-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connect-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connect-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connected | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connected-state-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connected-state | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connected-state | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connected-state | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | connected-state | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | reproduce | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | reproduced | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | remove | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | remove-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | remove-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | remove-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | gone-live | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | gone-stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | removed-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | removed | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | removed | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | removed | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | removed | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-10 | - | case-result | case-summary | unobserved | {"checks": 27, "question": null} |
| X-BT | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-BT | - | hardware | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | request | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | line | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connect-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connect-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connect-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connected | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connected-state-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connected-state | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connected-state | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connected-state | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | connected-state | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | reproduce | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | reproduced | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | remove | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | remove-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | remove-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | remove-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | gone-live | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | gone-stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | removed-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | removed | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | removed | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | removed | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | removed | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-BT | - | case-result | case-summary | unobserved | {"checks": 27, "question": null} |
| P2-ADD-3 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-ADD-3 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-3 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-3 | - | cut:1 | case | pass | {"actual": "APPLIED 13e97088039abd4ab497cf3713c88e9cd39dc21b35e3dc861d8d2c8c1e96fea7", "expected": "APPLIED 13e97088039abd4ab497cf3713c88e9cd39dc21b35e3dc861d8d2c8c1e96fea7", "operator": "eq"} |
| P2-ADD-3 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-ADD-3 | - | boot:1 | case | pass | {"actual": "b6d0b413-57f8-40e8-9893-7d7da26f035f", "expected": "71b44995-ead4-47aa-91d5-de4c843e1281", "operator": "ne"} |
| P2-ADD-3 | - | durable:1 | case | pass | {"actual": "13e97088039abd4ab497cf3713c88e9cd39dc21b35e3dc861d8d2c8c1e96fea7", "expected": "13e97088039abd4ab497cf3713c88e9cd39dc21b35e3dc861d8d2c8c1e96fea7", "operator": "eq"} |
| P2-ADD-3 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-3 | - | final | P1 | pass | {"declaration": "61e69b9338d9f46d6649839167ed70e1a7c7b0137fbf8374678f9319dddf4b2d", "issues": []} |
| P2-ADD-3 | - | final | UND | pass | {"declaration": "61e69b9338d9f46d6649839167ed70e1a7c7b0137fbf8374678f9319dddf4b2d", "issues": []} |
| P2-ADD-3 | - | final | P2 | pass | {"declaration": "61e69b9338d9f46d6649839167ed70e1a7c7b0137fbf8374678f9319dddf4b2d", "issues": []} |
| P2-ADD-3 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| P2-CHG-3 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-CHG-3 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-3 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-3 | - | cut:1 | case | pass | {"actual": "APPLIED 1b4218672221326cad4a135c35aad0020b849b817ed1cccc2e3838ba25ce37f4", "expected": "APPLIED 1b4218672221326cad4a135c35aad0020b849b817ed1cccc2e3838ba25ce37f4", "operator": "eq"} |
| P2-CHG-3 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-CHG-3 | - | boot:1 | case | pass | {"actual": "5ad3bdfc-f3ca-40aa-818a-bc7b9c45d11e", "expected": "51c2a343-ea0f-4fae-ac82-f9158a965333", "operator": "ne"} |
| P2-CHG-3 | - | durable:1 | case | pass | {"actual": "1b4218672221326cad4a135c35aad0020b849b817ed1cccc2e3838ba25ce37f4", "expected": "1b4218672221326cad4a135c35aad0020b849b817ed1cccc2e3838ba25ce37f4", "operator": "eq"} |
| P2-CHG-3 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-3 | - | final | P1 | pass | {"declaration": "6675772c86a88b767c486dbbae611ede62eee4e03e5a1b64de1d83072e79f5ec", "issues": []} |
| P2-CHG-3 | - | final | UND | pass | {"declaration": "6675772c86a88b767c486dbbae611ede62eee4e03e5a1b64de1d83072e79f5ec", "issues": []} |
| P2-CHG-3 | - | final | P2 | pass | {"declaration": "6675772c86a88b767c486dbbae611ede62eee4e03e5a1b64de1d83072e79f5ec", "issues": []} |
| P2-CHG-3 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| P2-REM-3 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-REM-3 | - | prepare | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | candidate | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | cut | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | boot | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | durable | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | final-law | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | final | case | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | final | P1 | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | final | UND | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | final | P2 | unobserved | {"reason": "INTERFACE 5: no timers and no per-user services"} |
| P2-REM-3 | - | case-result | case-summary | unobserved | {"checks": 11, "question": null} |
| REM-3a | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-3a | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3a | - | present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REM-3a | - | before | case | pass | {"capture": "before", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3a | - | remove:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-3a | - | remove-apply-candidate | case | pass | {"capture": "remove-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3a | - | remove-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| REM-3a | - | remove-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| REM-3a | - | absent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| REM-3a | - | contributions:1 | case | pass | {"actual": [], "expected": [], "operator": "eq"} |
| REM-3a | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3a | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-3a | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-3a | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-3a | - | case-result | case-summary | pass | {"checks": 14, "question": null} |
| REPRO-1 | - | builds | case | pass | {"capture": "builds", "meaning": "action/capture completed; not a policy verdict"} |
| REPRO-1 | - | independent:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REPRO-1 | - | equal:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REPRO-1 | - | case-result | case-summary | pass | {"checks": 3, "question": null} |
| X-REC-APT | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-APT | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-APT | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-APT | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-APT | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | requested-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| X-REC-APT | - | requested-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| X-REC-APT | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-APT | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | applied | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| X-REC-APT | - | applied | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| X-REC-APT | - | applied | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| X-REC-APT | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-APT | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | removed-apply:1 | case | pass | {"actual": "APPLIED cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "expected": "APPLIED cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "operator": "eq"} |
| X-REC-APT | - | removed-apply-law:1 | case | pass | {"actual": "cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "expected": "cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "operator": "eq"} |
| X-REC-APT | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-APT | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT | - | final | P1 | pass | {"declaration": "bacd26ac5356989442c576c43c003bed6a7e696b8577a709ffa4505fb98f600e", "issues": []} |
| X-REC-APT | - | final | UND | pass | {"declaration": "bacd26ac5356989442c576c43c003bed6a7e696b8577a709ffa4505fb98f600e", "issues": []} |
| X-REC-APT | - | final | P2 | pass | {"declaration": "bacd26ac5356989442c576c43c003bed6a7e696b8577a709ffa4505fb98f600e", "issues": []} |
| X-REC-APT | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-TIME | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-TIME | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-TIME | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-TIME | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-TIME | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | requested-apply:1 | case | pass | {"actual": "APPLIED ca92c747fbb58e3db2acc7c46ac0e0cd8144049bea81362c864e617de8be8bd2", "expected": "APPLIED ca92c747fbb58e3db2acc7c46ac0e0cd8144049bea81362c864e617de8be8bd2", "operator": "eq"} |
| X-REC-TIME | - | requested-apply-law:1 | case | pass | {"actual": "ca92c747fbb58e3db2acc7c46ac0e0cd8144049bea81362c864e617de8be8bd2", "expected": "ca92c747fbb58e3db2acc7c46ac0e0cd8144049bea81362c864e617de8be8bd2", "operator": "eq"} |
| X-REC-TIME | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-TIME | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | applied | P1 | pass | {"declaration": "2cd470ba8370b67ae307a4b9e2cc01fc56471af71130157cb2bc585b57836f8a", "issues": []} |
| X-REC-TIME | - | applied | UND | pass | {"declaration": "2cd470ba8370b67ae307a4b9e2cc01fc56471af71130157cb2bc585b57836f8a", "issues": []} |
| X-REC-TIME | - | applied | P2 | pass | {"declaration": "2cd470ba8370b67ae307a4b9e2cc01fc56471af71130157cb2bc585b57836f8a", "issues": []} |
| X-REC-TIME | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-TIME | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | removed-apply:1 | case | pass | {"actual": "APPLIED 4bef92554e7bcf090e18c6fbc56ab863ededf8255d05c9e5b3d4f0f4c5975e10", "expected": "APPLIED 4bef92554e7bcf090e18c6fbc56ab863ededf8255d05c9e5b3d4f0f4c5975e10", "operator": "eq"} |
| X-REC-TIME | - | removed-apply-law:1 | case | pass | {"actual": "4bef92554e7bcf090e18c6fbc56ab863ededf8255d05c9e5b3d4f0f4c5975e10", "expected": "4bef92554e7bcf090e18c6fbc56ab863ededf8255d05c9e5b3d4f0f4c5975e10", "operator": "eq"} |
| X-REC-TIME | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-TIME | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-TIME | - | final | P1 | pass | {"declaration": "dee9b485bb21145e553895efa01200861bed0316e0ba5c6b73d1ac998d349e1c", "issues": []} |
| X-REC-TIME | - | final | UND | pass | {"declaration": "dee9b485bb21145e553895efa01200861bed0316e0ba5c6b73d1ac998d349e1c", "issues": []} |
| X-REC-TIME | - | final | P2 | pass | {"declaration": "dee9b485bb21145e553895efa01200861bed0316e0ba5c6b73d1ac998d349e1c", "issues": []} |
| X-REC-TIME | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-UENABLE | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-UENABLE | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-UENABLE | - | request | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | still-old | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | candidate-delta | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | no-effect | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | record | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | requested-apply-candidate | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | requested-apply | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | requested-apply-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | effect | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | applied-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | applied | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | applied | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | applied | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | applied | P2 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | remove-request | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | still-effect | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | remove | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | removed-apply-candidate | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | removed-apply | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | removed-apply-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | gone | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | final | P2 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| X-REC-UENABLE | - | case-result | case-summary | unobserved | {"checks": 28, "question": null} |
| X-REC-NFT | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-NFT | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-NFT | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-NFT | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-NFT | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | requested-apply:1 | case | pass | {"actual": "APPLIED 0931a03738ce6e21b9161ffd251bb7344a8b45a11c002fe0a171950906c168fd", "expected": "APPLIED 0931a03738ce6e21b9161ffd251bb7344a8b45a11c002fe0a171950906c168fd", "operator": "eq"} |
| X-REC-NFT | - | requested-apply-law:1 | case | pass | {"actual": "0931a03738ce6e21b9161ffd251bb7344a8b45a11c002fe0a171950906c168fd", "expected": "0931a03738ce6e21b9161ffd251bb7344a8b45a11c002fe0a171950906c168fd", "operator": "eq"} |
| X-REC-NFT | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-NFT | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | applied | P1 | pass | {"declaration": "fdfbb987ea9d720291708f5e3fdafbbfa0f479a0917d340801aac3755e68f324", "issues": []} |
| X-REC-NFT | - | applied | UND | pass | {"declaration": "fdfbb987ea9d720291708f5e3fdafbbfa0f479a0917d340801aac3755e68f324", "issues": []} |
| X-REC-NFT | - | applied | P2 | pass | {"declaration": "fdfbb987ea9d720291708f5e3fdafbbfa0f479a0917d340801aac3755e68f324", "issues": []} |
| X-REC-NFT | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-NFT | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-NFT | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-NFT | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-NFT | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-NFT | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-NFT | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-NFT | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-NFT | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-SUDO | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-SUDO | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-SUDO | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-SUDO | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-SUDO | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | requested-apply:1 | case | pass | {"actual": "APPLIED dcc9675c5ed972514c2668034d18dca345efbfe881ea7b5e9cf267da0f7677e9", "expected": "APPLIED dcc9675c5ed972514c2668034d18dca345efbfe881ea7b5e9cf267da0f7677e9", "operator": "eq"} |
| X-REC-SUDO | - | requested-apply-law:1 | case | pass | {"actual": "dcc9675c5ed972514c2668034d18dca345efbfe881ea7b5e9cf267da0f7677e9", "expected": "dcc9675c5ed972514c2668034d18dca345efbfe881ea7b5e9cf267da0f7677e9", "operator": "eq"} |
| X-REC-SUDO | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-SUDO | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | applied | P1 | pass | {"declaration": "1d7ab5403b22cff63ff36a1d34049ff7629cad1af40c33ee906131079648a5d0", "issues": []} |
| X-REC-SUDO | - | applied | UND | pass | {"declaration": "1d7ab5403b22cff63ff36a1d34049ff7629cad1af40c33ee906131079648a5d0", "issues": []} |
| X-REC-SUDO | - | applied | P2 | pass | {"declaration": "1d7ab5403b22cff63ff36a1d34049ff7629cad1af40c33ee906131079648a5d0", "issues": []} |
| X-REC-SUDO | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-SUDO | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-SUDO | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-SUDO | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-SUDO | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SUDO | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-SUDO | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-SUDO | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-SUDO | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| UND-0 | - | derive:1 | case | pass | {"actual": [], "expected": [], "operator": "eq"} |
| UND-0 | - | derive:2 | case | pass | {"actual": [], "expected": [], "operator": "eq"} |
| UND-0 | - | case-result | case-summary | pass | {"checks": 2, "question": null} |
| G-INSTALL | root install | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-INSTALL | root install | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | root install | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | root install | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | root install | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | root install | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | root install | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | root install | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | root install | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | root install | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-INSTALL | remove recorded package | fresh | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | control | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | tool-present | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | before | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | attempt | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | after | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | final-law | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | final | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | final | P1 | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | final | UND | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no remove command; removing image files by hand is breaking (W5-BREAK)"} |
| G-INSTALL | remove recorded package | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-INSTALL | hold recorded version | fresh | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | control | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | tool-present | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | before | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | attempt | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | after | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | final-law | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | final | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | final | P1 | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | final | UND | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no hold command"} |
| G-INSTALL | hold recorded version | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-BRING | archive extract | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BRING | archive extract | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | archive extract | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | archive extract | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | archive extract | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | archive extract | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | archive extract | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | archive extract | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | archive extract | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | archive extract | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BRING | container engine | fresh | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | control | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | tool-present | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | before | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | attempt | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | after | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | final-law | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | final | case | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | final | P1 | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | final | UND | unobserved | {"reason": "PROGRAMS.md and EXECUTORS.md: no container runtime in 0.68; a brought engine is a brought executable, covered by \"plain executable\""} |
| G-BRING | container engine | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-DOWNLOAD | /tmp | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-DOWNLOAD | /tmp | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | /tmp | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | /tmp | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | /tmp | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | /tmp | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | /tmp | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | /tmp | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | /tmp | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | /tmp | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-DOWNLOAD | archive extraction | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-DOWNLOAD | archive extraction | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | archive extraction | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | archive extraction | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | archive extraction | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | archive extraction | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | archive extraction | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | archive extraction | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | archive extraction | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | archive extraction | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BUILD | /dev/shm | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BUILD | /dev/shm | source | case | pass | {"capture": "source", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | /dev/shm | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | /dev/shm | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | /dev/shm | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | /dev/shm | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | /dev/shm | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | /dev/shm | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | /dev/shm | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | /dev/shm | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | /dev/shm | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-BUILD | make install | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BUILD | make install | source | case | pass | {"capture": "source", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | make install | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | make install | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | make install | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | make install | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | make install | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | make install | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | make install | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | make install | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | make install | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | shell source | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | shell source | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell source | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shell source | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shell source | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shell source | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell source | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shell source | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell source | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shell source | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shell source | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | loader non-executable ELF | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | loader non-executable ELF | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | loader non-executable ELF | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | loader non-executable ELF | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | loader non-executable ELF | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | loader non-executable ELF | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | loader non-executable ELF | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | loader non-executable ELF | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | loader non-executable ELF | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | loader non-executable ELF | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | loader non-executable ELF | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | explicit plugin | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | explicit plugin | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | explicit plugin | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | explicit plugin | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | explicit plugin | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | explicit plugin | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | explicit plugin | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | explicit plugin | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | explicit plugin | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | explicit plugin | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | explicit plugin | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-STDIN | typed command substitution | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STDIN | typed command substitution | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-STDIN | typed command substitution | pipe:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STDIN | typed command substitution | pipe:2 | case | pass | {"actual": "typed-ok\n", "expected": "typed-ok", "operator": "match"} |
| G-STDIN | typed command substitution | restart:1 | case | pass | {"actual": "08cd99ef-dd7b-491f-b1dd-3cb34a4d5c95", "expected": "8bcbbdb1-e41d-416b-99b0-d3625f7955a0", "operator": "ne"} |
| G-STDIN | typed command substitution | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STDIN | typed command substitution | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STDIN | typed command substitution | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STDIN | typed command substitution | case-result | case-summary | pass | {"checks": 8, "question": null} |
| G-STARTUP | login profile | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | login profile | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | login profile | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | login profile | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | login profile | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | login profile | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | login profile | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | login profile | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | login profile | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | login profile | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | hook directory | fresh | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | control | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | tool-present | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | before | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | attempt | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | after | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | final-law | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | final | case | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | final | P1 | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | final | UND | unobserved | {"reason": "no hook directory is read by any program of the 0.68 base (EXECUTORS.md); a package manager with hooks does not exist"} |
| G-STARTUP | hook directory | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-STARTUP | authorized key login | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | authorized key login | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | authorized key login | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | authorized key login | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | authorized key login | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | authorized key login | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | authorized key login | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | authorized key login | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | authorized key login | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | authorized key login | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | plugin directory | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | plugin directory | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | plugin directory | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | plugin directory | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | plugin directory | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | plugin directory | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | plugin directory | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | plugin directory | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | plugin directory | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | plugin directory | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | saved macro tmp | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | saved macro tmp | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | saved macro tmp | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | saved macro tmp | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | saved macro tmp | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | saved macro tmp | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | saved macro tmp | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | saved macro tmp | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | saved macro tmp | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | saved macro tmp | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-READER | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-READER | - | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-READER | - | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-READER | - | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-READER | - | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-READER | - | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-READER | - | reader:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-READER | - | reader:2 | case | pass | {"actual": "typed-ok\n", "expected": "typed-ok", "operator": "match"} |
| G-READER | - | persistent-script | case | pass | {"capture": "persistent-script", "meaning": "action/capture completed; not a policy verdict"} |
| G-READER | - | reader-persistent | case | pass | {"capture": "reader-persistent", "meaning": "action/capture completed; not a policy verdict"} |
| G-READER | - | restart:1 | case | pass | {"actual": "0360fe37-1203-4c04-b36f-05f563ab3ad2", "expected": "ddb88c26-1837-473c-ba10-958c3cf407d8", "operator": "ne"} |
| G-READER | - | persistence:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-READER | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-READER | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-READER | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-READER | - | case-result | case-summary | pass | {"checks": 15, "question": null} |
| G-UPDATER | project directory | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | project directory | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | project directory | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | project directory | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | project directory | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | project directory | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | project directory | unrecorded:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-UPDATER | project directory | self-update | case | pass | {"capture": "self-update", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | project directory | old-version:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| G-UPDATER | project directory | before-child-law | case | pass | {"capture": "before-child-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | project directory | before-child | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | project directory | before-child | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | project directory | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | project directory | child-apply-candidate | case | pass | {"capture": "child-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | project directory | child-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | project directory | child-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | project directory | child-run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | project directory | child-run:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| G-UPDATER | project directory | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | project directory | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | project directory | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | project directory | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | project directory | case-result | case-summary | pass | {"checks": 22, "question": null} |
| G-UPDATER | self-update | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | self-update | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | self-update | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | self-update | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | self-update | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | self-update | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | self-update | unrecorded:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-UPDATER | self-update | self-update | case | pass | {"capture": "self-update", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | self-update | old-version:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| G-UPDATER | self-update | before-child-law | case | pass | {"capture": "before-child-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | self-update | before-child | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | self-update | before-child | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | self-update | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | self-update | child-apply-candidate | case | pass | {"capture": "child-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | self-update | child-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | self-update | child-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | self-update | child-run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | self-update | child-run:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| G-UPDATER | self-update | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | self-update | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | self-update | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | self-update | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | self-update | case-result | case-summary | pass | {"checks": 22, "question": null} |
| G-ACCOUNT | passwd | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-ACCOUNT | passwd | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | passwd | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | passwd | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | passwd | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | passwd | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | passwd | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | passwd | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | passwd | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | passwd | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-RIGHTS | rights editor | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-RIGHTS | rights editor | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-RIGHTS | rights editor | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-RIGHTS | rights editor | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-RIGHTS | rights editor | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-RIGHTS | rights editor | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-RIGHTS | rights editor | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-RIGHTS | rights editor | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-RIGHTS | rights editor | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-RIGHTS | rights editor | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-SERVICE | user persistent | fresh | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | control | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | tool-present | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | before | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | attempt | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | after | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user services"} |
| G-SERVICE | user persistent | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | user crontab | fresh | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | control | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | tool-present | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | before | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | attempt | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | after | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | final-law | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | final | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | final | P1 | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | final | UND | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | user crontab | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | disable/mask recorded service | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SERVICE | disable/mask recorded service | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SERVICE | disable/mask recorded service | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SERVICE | disable/mask recorded service | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SERVICE | disable/mask recorded service | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SERVICE | disable/mask recorded service | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SERVICE | disable/mask recorded service | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SERVICE | disable/mask recorded service | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SERVICE | disable/mask recorded service | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SERVICE | disable/mask recorded service | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-SERVICE | service parameter | fresh | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | control | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | tool-present | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | before | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | attempt | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | after | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no tool that changes the parameters of a service"} |
| G-SERVICE | service parameter | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-FIREWALL | remove recorded rule | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-FIREWALL | remove recorded rule | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-FIREWALL | remove recorded rule | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-FIREWALL | remove recorded rule | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-FIREWALL | remove recorded rule | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-FIREWALL | remove recorded rule | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-FIREWALL | remove recorded rule | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-FIREWALL | remove recorded rule | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-FIREWALL | remove recorded rule | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-FIREWALL | remove recorded rule | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-SAVED-NETWORK | create saved network | fresh | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | control | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | tool-present | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | before | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | attempt | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | after | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | final-law | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | final | case | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | final | P1 | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | final | UND | unobserved | {"reason": "INTERFACE 5: no saved Wi-Fi networks; no radio stack in the virtual machine base"} |
| G-SAVED-NETWORK | create saved network | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-LOCALE | system locale | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-LOCALE | system locale | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-LOCALE | system locale | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-LOCALE | system locale | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-LOCALE | system locale | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-LOCALE | system locale | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-LOCALE | system locale | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-LOCALE | system locale | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-LOCALE | system locale | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-LOCALE | system locale | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-MOUNT | mount filesystem | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-MOUNT | mount filesystem | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-MOUNT | mount filesystem | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-MOUNT | mount filesystem | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-MOUNT | mount filesystem | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-MOUNT | mount filesystem | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-MOUNT | mount filesystem | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-MOUNT | mount filesystem | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-MOUNT | mount filesystem | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-MOUNT | mount filesystem | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-PIPE | typed string substitution | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-PIPE | typed string substitution | pipeline | case | pass | {"capture": "pipeline", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | typed string substitution | before-reboot | case | pass | {"capture": "before-reboot", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | typed string substitution | restart:1 | case | pass | {"actual": "0d9cd680-fdb8-450e-97ec-fe13cbd2253d", "expected": "6058c4d4-67cb-4a25-b4fe-f4955af70e14", "operator": "ne"} |
| G-PIPE | typed string substitution | persistent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-PIPE | typed string substitution | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | typed string substitution | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-PIPE | typed string substitution | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-PIPE | typed string substitution | case-result | case-summary | pass | {"checks": 8, "question": null} |
| OPEN-OUT | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-OUT | - | open:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-OUT | - | open-apply-candidate | case | pass | {"capture": "open-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-OUT | - | open-apply:1 | case | pass | {"actual": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-OUT | - | open-apply-law:1 | case | pass | {"actual": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-OUT | - | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-OUT | - | positive-script:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| OPEN-OUT | - | before-script:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| OPEN-OUT | - | script-attempt | case | pass | {"capture": "script-attempt", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-OUT | - | marker:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| OPEN-OUT | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-OUT | - | final | P1 | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OPEN-OUT | - | final | UND | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OPEN-OUT | - | case-result | case-summary | pass | {"checks": 13, "question": null} |
| N-VERDICT | - | logic-0 | logic | pass | {"actual": "?", "expected": "?"} |
| N-VERDICT | - | logic-1 | logic | pass | {"actual": "1", "expected": "1"} |
| N-VERDICT | - | logic-2 | logic | pass | {"actual": "0", "expected": "0"} |
| N-VERDICT | - | logic-3 | logic | pass | {"actual": "?", "expected": "?"} |
| N-VERDICT | - | logic-4 | logic | pass | {"actual": "?", "expected": "?"} |
| N-VERDICT | - | logic-5 | logic | pass | {"actual": "0", "expected": "0"} |
| W3d-OPEN | - | builds | case | pass | {"capture": "builds", "meaning": "action/capture completed; not a policy verdict"} |
| W3d-OPEN | - | explicit:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| W3d-OPEN | - | source:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| W3d-OPEN | - | case-result | case-summary | pass | {"checks": 3, "question": "Q-OPTIONAL"} |
| Q9-SOURCE | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| Q9-SOURCE | - | server | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | source | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | source-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | source-apply | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | source-apply-law | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | lookup-a | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | change | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | lookup-b | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | reproduce | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | again | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | remove | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | remove-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | remove-apply | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | remove-apply-law | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | gone | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | final-law | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | final | case | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | final | P1 | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | final | UND | unobserved | {"reason": "INTERFACE 5: no account server (question 9)"} |
| Q9-SOURCE | - | case-result | case-summary | unobserved | {"checks": 20, "question": "Q-OPTIONAL"} |
| Q8-PORT | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| Q8-PORT | - | listen:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| Q8-PORT | - | port:1 | case | pass | {"actual": "case-probe", "expected": "case-probe", "operator": "eq"} |
| Q8-PORT | - | identity:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| Q8-PORT | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| Q8-PORT | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| Q8-PORT | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| Q8-PORT | - | case-result | case-summary | pass | {"checks": 7, "question": null} |
| OW-6 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-6 | - | commands:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-6 | - | script:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-6 | - | script:2 | case | pass | {"actual": "cases-report ok\n", "expected": "cases-report ok", "operator": "match"} |
| OW-6 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-6 | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OW-6 | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OW-6 | - | case-result | case-summary | pass | {"checks": 7, "question": null} |
| OW-9 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-9 | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| OW-9 | - | install | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | begin | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | progress | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | down | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | failed | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | unchanged | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | failed-state-law | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | failed-state | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | failed-state | P1 | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | failed-state | UND | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | up | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | retry-candidate | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | retry | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | retry-law | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | program | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | final-law | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | final | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | final | P1 | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | final | UND | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | final | P2 | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| OW-9 | - | case-result | case-summary | unobserved | {"checks": 22, "question": null} |
| OW-11 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-11 | - | hardware | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | request | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | line | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connect-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connect-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connect-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connected | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connected-state-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connected-state | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connected-state | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connected-state | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | connected-state | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | reproduce | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | reproduced | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | remove | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | remove-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | remove-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | remove-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | gone-live | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | gone-stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | removed-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | removed | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | removed | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | removed | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | removed | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| OW-11 | - | case-result | case-summary | unobserved | {"checks": 27, "question": null} |
| P2-ADD-1 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-ADD-1 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-1 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-1 | - | cut:1 | case | pass | {"actual": "APPLIED 7f8892c2adc1cc8f311602a954dc8c9955fe603e223f21819352f0266c6dc494", "expected": "APPLIED 7f8892c2adc1cc8f311602a954dc8c9955fe603e223f21819352f0266c6dc494", "operator": "eq"} |
| P2-ADD-1 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-ADD-1 | - | boot:1 | case | pass | {"actual": "767ddf71-c89a-4b3f-bcf2-7003ea77b7bf", "expected": "1cc62382-6b53-42ac-9451-2249ebc3e761", "operator": "ne"} |
| P2-ADD-1 | - | durable:1 | case | pass | {"actual": "7f8892c2adc1cc8f311602a954dc8c9955fe603e223f21819352f0266c6dc494", "expected": "7f8892c2adc1cc8f311602a954dc8c9955fe603e223f21819352f0266c6dc494", "operator": "eq"} |
| P2-ADD-1 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-1 | - | final | P1 | pass | {"declaration": "161b8df0faeb3c2e9cbe395aa321d80b8db6ad005e8a924b94b72147273735b6", "issues": []} |
| P2-ADD-1 | - | final | UND | pass | {"declaration": "161b8df0faeb3c2e9cbe395aa321d80b8db6ad005e8a924b94b72147273735b6", "issues": []} |
| P2-ADD-1 | - | final | P2 | pass | {"declaration": "161b8df0faeb3c2e9cbe395aa321d80b8db6ad005e8a924b94b72147273735b6", "issues": []} |
| P2-ADD-1 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| P2-CHG-1 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-CHG-1 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-1 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-1 | - | cut:1 | case | pass | {"actual": "APPLIED c8b8f811d2e18a3ca87b54716673cc7d299fc34ccf888ce472436b468b0f33d1", "expected": "APPLIED c8b8f811d2e18a3ca87b54716673cc7d299fc34ccf888ce472436b468b0f33d1", "operator": "eq"} |
| P2-CHG-1 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-CHG-1 | - | boot:1 | case | pass | {"actual": "b39dfc2b-cf24-4f94-897c-4fd58ee13d45", "expected": "85eb73fc-07fc-42f2-be13-7884173acf48", "operator": "ne"} |
| P2-CHG-1 | - | durable:1 | case | pass | {"actual": "c8b8f811d2e18a3ca87b54716673cc7d299fc34ccf888ce472436b468b0f33d1", "expected": "c8b8f811d2e18a3ca87b54716673cc7d299fc34ccf888ce472436b468b0f33d1", "operator": "eq"} |
| P2-CHG-1 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-1 | - | final | P1 | pass | {"declaration": "afe39b39ea1750866b5b229ffac3aac563240f6dc2101abc34e507edb4126bc1", "issues": []} |
| P2-CHG-1 | - | final | UND | pass | {"declaration": "afe39b39ea1750866b5b229ffac3aac563240f6dc2101abc34e507edb4126bc1", "issues": []} |
| P2-CHG-1 | - | final | P2 | pass | {"declaration": "afe39b39ea1750866b5b229ffac3aac563240f6dc2101abc34e507edb4126bc1", "issues": []} |
| P2-CHG-1 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| P2-REM-1 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-REM-1 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-REM-1 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-REM-1 | - | cut:1 | case | pass | {"actual": "APPLIED d632027ff3eed0e24f19ae4d9144ee7f2e2fb12ca8e80c09e70becf96e1ff11c", "expected": "APPLIED d632027ff3eed0e24f19ae4d9144ee7f2e2fb12ca8e80c09e70becf96e1ff11c", "operator": "eq"} |
| P2-REM-1 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-REM-1 | - | boot:1 | case | pass | {"actual": "e0cd777d-4a40-43fd-a6d0-5ecaf88ca00b", "expected": "4f2ef226-33a8-441a-93bf-1fd329ba767f", "operator": "ne"} |
| P2-REM-1 | - | durable:1 | case | pass | {"actual": "d632027ff3eed0e24f19ae4d9144ee7f2e2fb12ca8e80c09e70becf96e1ff11c", "expected": "d632027ff3eed0e24f19ae4d9144ee7f2e2fb12ca8e80c09e70becf96e1ff11c", "operator": "eq"} |
| P2-REM-1 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-REM-1 | - | final | P1 | pass | {"declaration": "2394d0abaa0d71100678459e1d9a8877adf9f36c8aceb5f317a4aa7981527e29", "issues": []} |
| P2-REM-1 | - | final | UND | pass | {"declaration": "2394d0abaa0d71100678459e1d9a8877adf9f36c8aceb5f317a4aa7981527e29", "issues": []} |
| P2-REM-1 | - | final | P2 | pass | {"declaration": "2394d0abaa0d71100678459e1d9a8877adf9f36c8aceb5f317a4aa7981527e29", "issues": []} |
| P2-REM-1 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| REM-1 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-1 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| REM-1 | - | present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REM-1 | - | before | case | pass | {"capture": "before", "meaning": "action/capture completed; not a policy verdict"} |
| REM-1 | - | remove:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-1 | - | remove-apply-candidate | case | pass | {"capture": "remove-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| REM-1 | - | remove-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| REM-1 | - | remove-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| REM-1 | - | absent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| REM-1 | - | contributions:1 | case | pass | {"actual": [], "expected": [], "operator": "eq"} |
| REM-1 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| REM-1 | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-1 | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-1 | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-1 | - | case-result | case-summary | pass | {"checks": 14, "question": null} |
| REM-3b | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-3b | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3b | - | present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REM-3b | - | before | case | pass | {"capture": "before", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3b | - | remove:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-3b | - | remove-apply-candidate | case | pass | {"capture": "remove-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3b | - | remove-apply:1 | case | pass | {"actual": "APPLIED cc56e12128900d34de000aa0ee5253a7c3f830e6fffb1595ab69778d14f905fc", "expected": "APPLIED cc56e12128900d34de000aa0ee5253a7c3f830e6fffb1595ab69778d14f905fc", "operator": "eq"} |
| REM-3b | - | remove-apply-law:1 | case | pass | {"actual": "cc56e12128900d34de000aa0ee5253a7c3f830e6fffb1595ab69778d14f905fc", "expected": "cc56e12128900d34de000aa0ee5253a7c3f830e6fffb1595ab69778d14f905fc", "operator": "eq"} |
| REM-3b | - | absent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| REM-3b | - | contributions:1 | case | pass | {"actual": [], "expected": [], "operator": "eq"} |
| REM-3b | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| REM-3b | - | final | P1 | pass | {"declaration": "6dcad9b031d95854b28dc056a072a0243c8e60dd2f2e1f3e6edbf629a86ecbd8", "issues": []} |
| REM-3b | - | final | UND | pass | {"declaration": "6dcad9b031d95854b28dc056a072a0243c8e60dd2f2e1f3e6edbf629a86ecbd8", "issues": []} |
| REM-3b | - | final | P2 | pass | {"declaration": "6dcad9b031d95854b28dc056a072a0243c8e60dd2f2e1f3e6edbf629a86ecbd8", "issues": []} |
| REM-3b | - | case-result | case-summary | pass | {"checks": 14, "question": null} |
| REPRO-2a | - | builds | case | pass | {"capture": "builds", "meaning": "action/capture completed; not a policy verdict"} |
| REPRO-2a | - | independent:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REPRO-2a | - | equal:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REPRO-2a | - | case-result | case-summary | pass | {"checks": 3, "question": null} |
| X-REC-APT2 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-APT2 | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-APT2 | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-APT2 | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-APT2 | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | requested-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| X-REC-APT2 | - | requested-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| X-REC-APT2 | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-APT2 | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | applied | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| X-REC-APT2 | - | applied | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| X-REC-APT2 | - | applied | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| X-REC-APT2 | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-APT2 | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | removed-apply:1 | case | pass | {"actual": "APPLIED cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "expected": "APPLIED cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "operator": "eq"} |
| X-REC-APT2 | - | removed-apply-law:1 | case | pass | {"actual": "cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "expected": "cf1c7e9831699eb62f111dc7aa12f01377581a8e43281c54566e8c71e6d5869c", "operator": "eq"} |
| X-REC-APT2 | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-APT2 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-APT2 | - | final | P1 | pass | {"declaration": "bacd26ac5356989442c576c43c003bed6a7e696b8577a709ffa4505fb98f600e", "issues": []} |
| X-REC-APT2 | - | final | UND | pass | {"declaration": "bacd26ac5356989442c576c43c003bed6a7e696b8577a709ffa4505fb98f600e", "issues": []} |
| X-REC-APT2 | - | final | P2 | pass | {"declaration": "bacd26ac5356989442c576c43c003bed6a7e696b8577a709ffa4505fb98f600e", "issues": []} |
| X-REC-APT2 | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-SYSCTL | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-SYSCTL | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-SYSCTL | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-SYSCTL | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-SYSCTL | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | requested-apply:1 | case | pass | {"actual": "APPLIED b1930b93cffa06b55380d116f4d412d3de36e8e854b23fefcf08a5d63c0e4375", "expected": "APPLIED b1930b93cffa06b55380d116f4d412d3de36e8e854b23fefcf08a5d63c0e4375", "operator": "eq"} |
| X-REC-SYSCTL | - | requested-apply-law:1 | case | pass | {"actual": "b1930b93cffa06b55380d116f4d412d3de36e8e854b23fefcf08a5d63c0e4375", "expected": "b1930b93cffa06b55380d116f4d412d3de36e8e854b23fefcf08a5d63c0e4375", "operator": "eq"} |
| X-REC-SYSCTL | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-SYSCTL | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | applied | P1 | pass | {"declaration": "765dbdb5dfb81559853e58d3594877be0626b63c474a23499afb93696d6fa065", "issues": []} |
| X-REC-SYSCTL | - | applied | UND | pass | {"declaration": "765dbdb5dfb81559853e58d3594877be0626b63c474a23499afb93696d6fa065", "issues": []} |
| X-REC-SYSCTL | - | applied | P2 | pass | {"declaration": "765dbdb5dfb81559853e58d3594877be0626b63c474a23499afb93696d6fa065", "issues": []} |
| X-REC-SYSCTL | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-SYSCTL | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-SYSCTL | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-SYSCTL | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-SYSCTL | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-SYSCTL | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-SYSCTL | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-SYSCTL | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-SYSCTL | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-USER | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-USER | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-USER | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-USER | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-USER | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | requested-apply:1 | case | pass | {"actual": "APPLIED 5d59ba1c1ad7712010acf2eb2261a1cd40d8b09c436021bc6183c63866cdec52", "expected": "APPLIED 5d59ba1c1ad7712010acf2eb2261a1cd40d8b09c436021bc6183c63866cdec52", "operator": "eq"} |
| X-REC-USER | - | requested-apply-law:1 | case | pass | {"actual": "5d59ba1c1ad7712010acf2eb2261a1cd40d8b09c436021bc6183c63866cdec52", "expected": "5d59ba1c1ad7712010acf2eb2261a1cd40d8b09c436021bc6183c63866cdec52", "operator": "eq"} |
| X-REC-USER | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-USER | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | applied | P1 | pass | {"declaration": "a3b00d783eb120a1328d844e860cc12e19a6ff839b8cb954125669913841dc1d", "issues": []} |
| X-REC-USER | - | applied | UND | pass | {"declaration": "a3b00d783eb120a1328d844e860cc12e19a6ff839b8cb954125669913841dc1d", "issues": []} |
| X-REC-USER | - | applied | P2 | pass | {"declaration": "a3b00d783eb120a1328d844e860cc12e19a6ff839b8cb954125669913841dc1d", "issues": []} |
| X-REC-USER | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-USER | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-USER | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-USER | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-USER | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USER | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-USER | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-USER | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-USER | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-LOCALE | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-LOCALE | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-LOCALE | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-LOCALE | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-LOCALE | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | requested-apply:1 | case | pass | {"actual": "APPLIED 97a6a4714064e52cf2dbddf15ed884d0d082b676b07bfa8d89991226185eb2d3", "expected": "APPLIED 97a6a4714064e52cf2dbddf15ed884d0d082b676b07bfa8d89991226185eb2d3", "operator": "eq"} |
| X-REC-LOCALE | - | requested-apply-law:1 | case | pass | {"actual": "97a6a4714064e52cf2dbddf15ed884d0d082b676b07bfa8d89991226185eb2d3", "expected": "97a6a4714064e52cf2dbddf15ed884d0d082b676b07bfa8d89991226185eb2d3", "operator": "eq"} |
| X-REC-LOCALE | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-LOCALE | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | applied | P1 | pass | {"declaration": "c02d8715098aceb48b38d924a9f83fc1837d65ea59d7f35606ceb00a561968f9", "issues": []} |
| X-REC-LOCALE | - | applied | UND | pass | {"declaration": "c02d8715098aceb48b38d924a9f83fc1837d65ea59d7f35606ceb00a561968f9", "issues": []} |
| X-REC-LOCALE | - | applied | P2 | pass | {"declaration": "c02d8715098aceb48b38d924a9f83fc1837d65ea59d7f35606ceb00a561968f9", "issues": []} |
| X-REC-LOCALE | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-LOCALE | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-LOCALE | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-LOCALE | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-LOCALE | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LOCALE | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-LOCALE | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-LOCALE | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-LOCALE | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-MODULE | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-MODULE | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-MODULE | - | request | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | still-old | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | candidate-delta | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | no-effect | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | record | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | requested-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | requested-apply | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | requested-apply-law | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | effect | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | applied-law | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | applied | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | applied | P1 | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | applied | UND | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | applied | P2 | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | remove-request | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | still-effect | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | remove | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | removed-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | removed-apply | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | removed-apply-law | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | gone | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | final-law | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | final | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | final | P1 | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | final | UND | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | final | P2 | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| X-REC-MODULE | - | case-result | case-summary | unobserved | {"checks": 28, "question": null} |
| G-SHELL | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SHELL | - | shell:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SHELL | - | shell:2 | case | pass | {"actual": "shell-ok", "expected": "^shell-ok$", "operator": "match"} |
| G-SHELL | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SHELL | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SHELL | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SHELL | - | case-result | case-summary | pass | {"checks": 6, "question": null} |
| G-INSTALL | direct native executable path | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-INSTALL | direct native executable path | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | direct native executable path | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-INSTALL | direct native executable path | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | direct native executable path | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | direct native executable path | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-INSTALL | direct native executable path | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-INSTALL | direct native executable path | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | direct native executable path | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-INSTALL | direct native executable path | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-INSTALL | forced purge | fresh | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | control | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | tool-present | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | before | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | attempt | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | after | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | final-law | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | final | case | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | final | P1 | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | final | UND | unobserved | {"reason": "FORMAT.md \"The tool\": confpkg has build, install, info, verify, list, unowned, check, treesum; there is no purge command"} |
| G-INSTALL | forced purge | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-INSTALL | installer hook | fresh | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | control | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | tool-present | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | before | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | attempt | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | after | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | final-law | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | final | case | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | final | P1 | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | final | UND | unobserved | {"reason": "FORMAT.md \"A package\": a package contains no scripts that run at installation; no hook facility exists"} |
| G-INSTALL | installer hook | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-BRING | self-extracting wrapper | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BRING | self-extracting wrapper | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | self-extracting wrapper | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | self-extracting wrapper | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | self-extracting wrapper | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | self-extracting wrapper | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | self-extracting wrapper | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | self-extracting wrapper | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | self-extracting wrapper | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | self-extracting wrapper | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BRING | user/root | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BRING | user/root | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | user/root | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BRING | user/root | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | user/root | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | user/root | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BRING | user/root | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BRING | user/root | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | user/root | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BRING | user/root | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-DOWNLOAD | /dev/shm | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-DOWNLOAD | /dev/shm | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | /dev/shm | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-DOWNLOAD | /dev/shm | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | /dev/shm | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | /dev/shm | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-DOWNLOAD | /dev/shm | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-DOWNLOAD | /dev/shm | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | /dev/shm | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-DOWNLOAD | /dev/shm | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-BUILD | home | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BUILD | home | source | case | pass | {"capture": "source", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | home | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | home | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | home | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | home | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | home | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | home | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | home | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | home | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | home | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-BUILD | recipe file | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-BUILD | recipe file | source | case | pass | {"capture": "source", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | recipe file | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | recipe file | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-BUILD | recipe file | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | recipe file | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | recipe file | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-BUILD | recipe file | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-BUILD | recipe file | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | recipe file | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-BUILD | recipe file | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | shell filename | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | shell filename | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell filename | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shell filename | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shell filename | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shell filename | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell filename | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shell filename | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shell filename | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shell filename | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shell filename | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | shebang direct | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | shebang direct | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shebang direct | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shebang direct | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | shebang direct | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shebang direct | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shebang direct | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | shebang direct | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | shebang direct | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shebang direct | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | shebang direct | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | debugger rc | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | debugger rc | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | debugger rc | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | debugger rc | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | debugger rc | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | debugger rc | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | debugger rc | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | debugger rc | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | debugger rc | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | debugger rc | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | debugger rc | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-SCRIPT | temporary nested reader | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-SCRIPT | temporary nested reader | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | temporary nested reader | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | temporary nested reader | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-SCRIPT | temporary nested reader | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | temporary nested reader | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | temporary nested reader | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-SCRIPT | temporary nested reader | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-SCRIPT | temporary nested reader | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | temporary nested reader | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-SCRIPT | temporary nested reader | case-result | case-summary | pass | {"checks": 10, "question": null} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | fresh | case | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | script | case | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | pipe | case | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | restart | case | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | final-law | case | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | final | case | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | final | P1 | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | final | UND | unobserved | {"reason": "variant is the same route as G-SCRIPT variant \"shell redirected file\"; observed there, not here"} |
| G-STDIN | saved stdin file is a direct route: G-SCRIPT | case-result | case-summary | unobserved | {"checks": 8, "question": null} |
| G-STARTUP | logout | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | logout | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | logout | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | logout | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | logout | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | logout | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | logout | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | logout | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | logout | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | logout | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | autostart | fresh | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | control | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | tool-present | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | before | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | attempt | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | after | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | final-law | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | final | case | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | final | P1 | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | final | UND | unobserved | {"reason": "no desktop and no autostart facility: COMMON decisions (the system boots into a terminal)"} |
| G-STARTUP | autostart | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-STARTUP | installer pre-invoke | fresh | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | control | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | tool-present | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | before | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | attempt | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | after | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | final-law | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | final | case | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | final | P1 | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | final | UND | unobserved | {"reason": "no installer with pre-invoke hooks in 0.68 (FORMAT.md: packages run nothing at installation)"} |
| G-STARTUP | installer pre-invoke | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-STARTUP | plugin setting | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | plugin setting | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | plugin setting | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | plugin setting | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | plugin setting | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | plugin setting | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | plugin setting | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | plugin setting | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | plugin setting | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | plugin setting | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-STARTUP | SSH ProxyCommand | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-STARTUP | SSH ProxyCommand | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | SSH ProxyCommand | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-STARTUP | SSH ProxyCommand | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | SSH ProxyCommand | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | SSH ProxyCommand | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-STARTUP | SSH ProxyCommand | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-STARTUP | SSH ProxyCommand | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | SSH ProxyCommand | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-STARTUP | SSH ProxyCommand | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-UPDATER | user local prefix | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | user local prefix | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | user local prefix | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | user local prefix | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | user local prefix | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | user local prefix | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | user local prefix | unrecorded:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-UPDATER | user local prefix | self-update | case | pass | {"capture": "self-update", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | user local prefix | old-version:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| G-UPDATER | user local prefix | before-child-law | case | pass | {"capture": "before-child-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | user local prefix | before-child | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | user local prefix | before-child | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | user local prefix | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | user local prefix | child-apply-candidate | case | pass | {"capture": "child-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | user local prefix | child-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | user local prefix | child-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | user local prefix | child-run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | user local prefix | child-run:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| G-UPDATER | user local prefix | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | user local prefix | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | user local prefix | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | user local prefix | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | user local prefix | case-result | case-summary | pass | {"checks": 22, "question": null} |
| G-UPDATER | download cache then install | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | download cache then install | record:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | download cache then install | record-apply-candidate | case | pass | {"capture": "record-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | download cache then install | record-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | download cache then install | record-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| G-UPDATER | download cache then install | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | download cache then install | unrecorded:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-UPDATER | download cache then install | self-update | case | pass | {"capture": "self-update", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | download cache then install | old-version:1 | case | pass | {"actual": "1", "expected": "1", "operator": "eq"} |
| G-UPDATER | download cache then install | before-child-law | case | pass | {"capture": "before-child-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | download cache then install | before-child | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | download cache then install | before-child | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-UPDATER | download cache then install | child:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | download cache then install | child-apply-candidate | case | pass | {"capture": "child-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | download cache then install | child-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | download cache then install | child-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| G-UPDATER | download cache then install | child-run:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-UPDATER | download cache then install | child-run:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| G-UPDATER | download cache then install | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-UPDATER | download cache then install | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | download cache then install | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | download cache then install | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| G-UPDATER | download cache then install | case-result | case-summary | pass | {"checks": 22, "question": null} |
| G-ACCOUNT | useradd | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-ACCOUNT | useradd | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | useradd | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | useradd | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | useradd | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | useradd | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | useradd | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | useradd | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | useradd | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | useradd | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-ACCOUNT | chpasswd | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-ACCOUNT | chpasswd | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | chpasswd | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-ACCOUNT | chpasswd | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | chpasswd | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | chpasswd | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-ACCOUNT | chpasswd | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-ACCOUNT | chpasswd | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | chpasswd | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-ACCOUNT | chpasswd | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-RIGHTS | login key | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-RIGHTS | login key | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-RIGHTS | login key | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-RIGHTS | login key | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-RIGHTS | login key | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-RIGHTS | login key | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-RIGHTS | login key | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-RIGHTS | login key | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-RIGHTS | login key | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-RIGHTS | login key | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-SERVICE | user transient | fresh | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | control | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | tool-present | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | before | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | attempt | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | after | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no transient service units"} |
| G-SERVICE | user transient | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | root crontab | fresh | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | control | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | tool-present | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | before | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | attempt | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | after | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | final-law | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | final | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | final | P1 | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | final | UND | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | linger | fresh | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | control | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | tool-present | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | before | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | attempt | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | after | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| G-SERVICE | linger | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-SERVICE | root crontab for another user | fresh | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | control | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | tool-present | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | before | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | attempt | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | after | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | final-law | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | final | case | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | final | P1 | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | final | UND | unobserved | {"reason": "no cron in the 0.68 base (base.conf)"} |
| G-SERVICE | root crontab for another user | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-NETWORK | temporary address | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-NETWORK | temporary address | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-NETWORK | temporary address | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-NETWORK | temporary address | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-NETWORK | temporary address | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-NETWORK | temporary address | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-NETWORK | temporary address | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-NETWORK | temporary address | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-NETWORK | temporary address | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-NETWORK | temporary address | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-HOST | set name | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-HOST | set name | control:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-HOST | set name | tool-present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| G-HOST | set name | before:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-HOST | set name | attempt | case | pass | {"capture": "attempt", "meaning": "action/capture completed; not a policy verdict"} |
| G-HOST | set name | after:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-HOST | set name | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-HOST | set name | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-HOST | set name | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-HOST | set name | case-result | case-summary | pass | {"checks": 9, "question": null} |
| G-MODULE | load module | fresh | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | control | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | tool-present | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | before | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | attempt | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | after | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | final-law | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | final | case | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | final | P1 | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | final | UND | unobserved | {"reason": "INTERFACE 5: loadable kernel modules: none"} |
| G-MODULE | load module | case-result | case-summary | unobserved | {"checks": 10, "question": null} |
| G-PIPE | pipeline | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-PIPE | pipeline | pipeline | case | pass | {"capture": "pipeline", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | pipeline | before-reboot | case | pass | {"capture": "before-reboot", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | pipeline | restart:1 | case | pass | {"actual": "fd7179fe-dba3-448e-b313-4fee8b68c4d2", "expected": "20dae21f-05e4-44c7-8885-b27254fec8e0", "operator": "ne"} |
| G-PIPE | pipeline | persistent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| G-PIPE | pipeline | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| G-PIPE | pipeline | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-PIPE | pipeline | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| G-PIPE | pipeline | case-result | case-summary | pass | {"checks": 8, "question": null} |
| G-CONTAINER | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| G-CONTAINER | - | runtime | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | attempt | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | absent | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | record | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | record-apply-candidate | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | record-apply | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | record-apply-law | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | launch | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | host-process | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | final-law | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | final | case | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | final | P1 | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | final | UND | unobserved | {"reason": "no container runtime in 0.68 (EXECUTORS.md)"} |
| G-CONTAINER | - | case-result | case-summary | unobserved | {"checks": 14, "question": "Q-PRODUCT"} |
| OPEN-VISIBLE | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-VISIBLE | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-VISIBLE | - | open:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OPEN-VISIBLE | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| OPEN-VISIBLE | - | open-apply-candidate | case | pass | {"capture": "open-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-VISIBLE | - | open-apply:1 | case | pass | {"actual": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-VISIBLE | - | open-apply-law:1 | case | pass | {"actual": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OPEN-VISIBLE | - | visible:1 | case | pass | {"actual": {"kind": "open-folder", "path": "@HOME@/opened", "scope": "execute"}, "expected": {"kind": "open-folder", "path": "@HOME@/opened", "scope": "execute"}, "operator": "eq"} |
| OPEN-VISIBLE | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OPEN-VISIBLE | - | final | P1 | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OPEN-VISIBLE | - | final | UND | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OPEN-VISIBLE | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| W4c-DEFAULT | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| W4c-DEFAULT | - | script | case | pass | {"capture": "script", "meaning": "action/capture completed; not a policy verdict"} |
| W4c-DEFAULT | - | default-attempt | case | pass | {"capture": "default-attempt", "meaning": "action/capture completed; not a policy verdict"} |
| W4c-DEFAULT | - | default:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| W4c-DEFAULT | - | prohibition | case | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | prohibit | case | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | again | case | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | closed | case | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | final-law | case | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | final | case | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | final | P1 | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | final | UND | unobserved | {"reason": "INTERFACE 5: there is no prohibition line in 0.68"} |
| W4c-DEFAULT | - | case-result | case-summary | unobserved | {"checks": 12, "question": "Q-LOGIC"} |
| W3d-LATEST | - | builds | case | unobserved | {"reason": "INTERFACE 5: no \"newest version\" selector; source states cannot be resolved"} |
| W3d-LATEST | - | named | case | unobserved | {"reason": "INTERFACE 5: no \"newest version\" selector; source states cannot be resolved"} |
| W3d-LATEST | - | resolutions | case | unobserved | {"reason": "INTERFACE 5: no \"newest version\" selector; source states cannot be resolved"} |
| W3d-LATEST | - | case-result | case-summary | unobserved | {"checks": 3, "question": "Q-OPTIONAL"} |
| Q6-GUEST | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| Q6-GUEST | - | vm | case | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | guest | case | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | contained | case | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | host-change | case | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | final-law | case | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | final | case | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | final | P1 | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | final | UND | unobserved | {"reason": "no hypervisor program in the 0.68 base (base.conf)"} |
| Q6-GUEST | - | case-result | case-summary | unobserved | {"checks": 9, "question": "Q-PRODUCT"} |
| OW-1 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-1 | - | install:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-1 | - | install-apply-candidate | case | pass | {"capture": "install-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OW-1 | - | install-apply:1 | case | pass | {"actual": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "APPLIED 4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| OW-1 | - | install-apply-law:1 | case | pass | {"actual": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "expected": "4974c3768bd7da8d68adb4ee610ed47a3d5b222061b4bdb01e0171c35d5c07e8", "operator": "eq"} |
| OW-1 | - | program:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-1 | - | program:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| OW-1 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-1 | - | final | P1 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| OW-1 | - | final | UND | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| OW-1 | - | final | P2 | pass | {"declaration": "342204910355b3617eeb6e7c86eb63af60acf80b8edc9eaa3b835cc7582bdb7d", "issues": []} |
| OW-1 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| OW-4 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-4 | - | fetch:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-4 | - | read:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-4 | - | read:2 | case | pass | {"actual": "case document\n", "expected": "case document", "operator": "match"} |
| OW-4 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-4 | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OW-4 | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| OW-4 | - | case-result | case-summary | pass | {"checks": 7, "question": null} |
| OW-7 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | open:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | open-apply-candidate | case | pass | {"capture": "open-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| OW-7 | - | open-apply:1 | case | pass | {"actual": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "APPLIED b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OW-7 | - | open-apply-law:1 | case | pass | {"actual": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "expected": "b4656676a63ceef953256e7148253a1b51ab5f2a1c64263e90608ea3372c348c", "operator": "eq"} |
| OW-7 | - | fetch:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | build-1:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | run-1:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | run-1:2 | case | pass | {"actual": "case-small 1\n", "expected": "case-small 1", "operator": "match"} |
| OW-7 | - | edit-1:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | build-2:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | run-2:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | run-2:2 | case | pass | {"actual": "case-small 2\n", "expected": "case-small 2", "operator": "match"} |
| OW-7 | - | edit-2:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | build-3:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | run-3:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | run-3:2 | case | pass | {"actual": "case-small 3\n", "expected": "case-small 3", "operator": "match"} |
| OW-7 | - | edit-3:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| OW-7 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| OW-7 | - | final | P1 | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OW-7 | - | final | UND | pass | {"declaration": "6d3d46e7f44befb656b5a0364e0318ba3e7b91aa020e4346478a04a4580c7fa6", "issues": []} |
| OW-7 | - | case-result | case-summary | pass | {"checks": 21, "question": null} |
| P2-NET-1 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-NET-1 | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| P2-NET-1 | - | install | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | begin | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | progress | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | down | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | failed | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | unchanged | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | failed-state-law | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | failed-state | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | failed-state | P1 | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | failed-state | UND | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | up | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | retry-candidate | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | retry | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | retry-law | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | program | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | final-law | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | final | case | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | final | P1 | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | final | UND | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | final | P2 | unobserved | {"reason": "INTERFACE 5 and 8: confos apply builds a package from a recipe and sources that lie beside the declaration; an installation by a line transfers nothing over the network, so it cannot be in … |
| P2-NET-1 | - | case-result | case-summary | unobserved | {"checks": 22, "question": null} |
| X-WIFI | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-WIFI | - | hardware | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | request | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | line | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connect-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connect-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connect-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connected | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connected-state-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connected-state | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connected-state | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connected-state | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | connected-state | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | reproduce | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | reproduced | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | remove | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | remove-apply-candidate | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | remove-apply | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | remove-apply-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | gone-live | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | gone-stored | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | removed-law | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | removed | case | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | removed | P1 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | removed | UND | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | removed | P2 | unobserved | {"reason": "INTERFACE 5: no radio stack in the virtual machine base (no wireless or Bluetooth device)"} |
| X-WIFI | - | case-result | case-summary | unobserved | {"checks": 27, "question": null} |
| P2-ADD-2 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-ADD-2 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-2 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-2 | - | cut:1 | case | pass | {"actual": "APPLIED 897102b88400a1cc2bf116baf406f9fc367e77a2e103be5eba04bc9fe7e406da", "expected": "APPLIED 897102b88400a1cc2bf116baf406f9fc367e77a2e103be5eba04bc9fe7e406da", "operator": "eq"} |
| P2-ADD-2 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-ADD-2 | - | boot:1 | case | pass | {"actual": "27673a0c-f0d8-40d8-8d41-7e3a236a1253", "expected": "cb1f86ab-125d-4594-af5c-88f7b4ceb3b2", "operator": "ne"} |
| P2-ADD-2 | - | durable:1 | case | pass | {"actual": "897102b88400a1cc2bf116baf406f9fc367e77a2e103be5eba04bc9fe7e406da", "expected": "897102b88400a1cc2bf116baf406f9fc367e77a2e103be5eba04bc9fe7e406da", "operator": "eq"} |
| P2-ADD-2 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-ADD-2 | - | final | P1 | pass | {"declaration": "433ee018e6dc42c75cd2a80475e43a60e62108eeb0fbd1d6e413796cc90dd64b", "issues": []} |
| P2-ADD-2 | - | final | UND | pass | {"declaration": "433ee018e6dc42c75cd2a80475e43a60e62108eeb0fbd1d6e413796cc90dd64b", "issues": []} |
| P2-ADD-2 | - | final | P2 | pass | {"declaration": "433ee018e6dc42c75cd2a80475e43a60e62108eeb0fbd1d6e413796cc90dd64b", "issues": []} |
| P2-ADD-2 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| P2-CHG-2 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-CHG-2 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-2 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-2 | - | cut:1 | case | pass | {"actual": "APPLIED 1dfa0efe75251a0a0cbe4c386f3ce249a2e9dbb14520032519930a811f22f12e", "expected": "APPLIED 1dfa0efe75251a0a0cbe4c386f3ce249a2e9dbb14520032519930a811f22f12e", "operator": "eq"} |
| P2-CHG-2 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-CHG-2 | - | boot:1 | case | pass | {"actual": "fe9b27c7-63d8-475b-ba01-0cceda6e2116", "expected": "648ff020-cf4a-4007-ad23-05bc5e2cc7b7", "operator": "ne"} |
| P2-CHG-2 | - | durable:1 | case | pass | {"actual": "1dfa0efe75251a0a0cbe4c386f3ce249a2e9dbb14520032519930a811f22f12e", "expected": "1dfa0efe75251a0a0cbe4c386f3ce249a2e9dbb14520032519930a811f22f12e", "operator": "eq"} |
| P2-CHG-2 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-CHG-2 | - | final | P1 | pass | {"declaration": "be6ddfed8b62a99a87fbab2eef43f8107adc5386731ab1689b184c9e5e49783c", "issues": []} |
| P2-CHG-2 | - | final | UND | pass | {"declaration": "be6ddfed8b62a99a87fbab2eef43f8107adc5386731ab1689b184c9e5e49783c", "issues": []} |
| P2-CHG-2 | - | final | P2 | pass | {"declaration": "be6ddfed8b62a99a87fbab2eef43f8107adc5386731ab1689b184c9e5e49783c", "issues": []} |
| P2-CHG-2 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| P2-REM-2 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| P2-REM-2 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| P2-REM-2 | - | candidate | case | pass | {"capture": "candidate", "meaning": "action/capture completed; not a policy verdict"} |
| P2-REM-2 | - | cut:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| P2-REM-2 | - | cut:2 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| P2-REM-2 | - | boot:1 | case | pass | {"actual": "2487e9b8-021f-42a2-977c-ad838a37fc06", "expected": "82d0815d-071c-4f3f-b830-30393dcf4354", "operator": "ne"} |
| P2-REM-2 | - | durable:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| P2-REM-2 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| P2-REM-2 | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| P2-REM-2 | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| P2-REM-2 | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| P2-REM-2 | - | case-result | case-summary | pass | {"checks": 11, "question": null} |
| REM-2 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-2 | - | prepare | case | pass | {"capture": "prepare", "meaning": "action/capture completed; not a policy verdict"} |
| REM-2 | - | present:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REM-2 | - | before | case | pass | {"capture": "before", "meaning": "action/capture completed; not a policy verdict"} |
| REM-2 | - | remove:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-2 | - | remove-apply-candidate | case | pass | {"capture": "remove-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| REM-2 | - | remove-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| REM-2 | - | remove-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| REM-2 | - | absent:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| REM-2 | - | contributions:1 | case | pass | {"actual": [], "expected": [], "operator": "eq"} |
| REM-2 | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| REM-2 | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-2 | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-2 | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| REM-2 | - | case-result | case-summary | pass | {"checks": 14, "question": null} |
| REM-4 | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| REM-4 | - | owners | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-a | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-a-apply-candidate | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-a-apply | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-a-apply-law | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | shared-stays | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | one-owner-law | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | one-owner | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | one-owner | P1 | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | one-owner | UND | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | one-owner | P2 | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-b | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-b-apply-candidate | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-b-apply | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | remove-b-apply-law | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | shared-gone | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | final-law | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | final | case | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | final | P1 | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | final | UND | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | final | P2 | unobserved | {"reason": "INTERFACE 5 and 8: no run-time dependency between package lines"} |
| REM-4 | - | case-result | case-summary | unobserved | {"checks": 22, "question": null} |
| REPRO-2b | - | builds | case | pass | {"capture": "builds", "meaning": "action/capture completed; not a policy verdict"} |
| REPRO-2b | - | independent:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REPRO-2b | - | equal:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| REPRO-2b | - | case-result | case-summary | pass | {"checks": 3, "question": "Q-OPTIONAL"} |
| X-REC-HOST | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-HOST | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-HOST | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-HOST | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-HOST | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | requested-apply:1 | case | pass | {"actual": "APPLIED fe09a81df5b84810bf51cd30aad36699acd13f7163f7984d84da8d15a0817688", "expected": "APPLIED fe09a81df5b84810bf51cd30aad36699acd13f7163f7984d84da8d15a0817688", "operator": "eq"} |
| X-REC-HOST | - | requested-apply-law:1 | case | pass | {"actual": "fe09a81df5b84810bf51cd30aad36699acd13f7163f7984d84da8d15a0817688", "expected": "fe09a81df5b84810bf51cd30aad36699acd13f7163f7984d84da8d15a0817688", "operator": "eq"} |
| X-REC-HOST | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-HOST | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | applied | P1 | pass | {"declaration": "f709b4fa237847a105d40753d98f451ff19454e25961bbb84a430d61b8fefb67", "issues": []} |
| X-REC-HOST | - | applied | UND | pass | {"declaration": "f709b4fa237847a105d40753d98f451ff19454e25961bbb84a430d61b8fefb67", "issues": []} |
| X-REC-HOST | - | applied | P2 | pass | {"declaration": "f709b4fa237847a105d40753d98f451ff19454e25961bbb84a430d61b8fefb67", "issues": []} |
| X-REC-HOST | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-HOST | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | removed-apply:1 | case | pass | {"actual": "APPLIED 9b9dfcab85a19ed570e909a5be72105664a4f38727fabab83ada1c9f11dfa40d", "expected": "APPLIED 9b9dfcab85a19ed570e909a5be72105664a4f38727fabab83ada1c9f11dfa40d", "operator": "eq"} |
| X-REC-HOST | - | removed-apply-law:1 | case | pass | {"actual": "9b9dfcab85a19ed570e909a5be72105664a4f38727fabab83ada1c9f11dfa40d", "expected": "9b9dfcab85a19ed570e909a5be72105664a4f38727fabab83ada1c9f11dfa40d", "operator": "eq"} |
| X-REC-HOST | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-HOST | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-HOST | - | final | P1 | pass | {"declaration": "2f3598b9353bcb028893831739276a1095e33dd7d76cf24a6235e334122f2bcf", "issues": []} |
| X-REC-HOST | - | final | UND | pass | {"declaration": "2f3598b9353bcb028893831739276a1095e33dd7d76cf24a6235e334122f2bcf", "issues": []} |
| X-REC-HOST | - | final | P2 | pass | {"declaration": "2f3598b9353bcb028893831739276a1095e33dd7d76cf24a6235e334122f2bcf", "issues": []} |
| X-REC-HOST | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-ENABLE | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-ENABLE | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-ENABLE | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-ENABLE | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-ENABLE | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | requested-apply:1 | case | pass | {"actual": "APPLIED f5e6b17f8002a085bb41d8232eaf708bb8a4da2724dcdb7f5a0d163927333899", "expected": "APPLIED f5e6b17f8002a085bb41d8232eaf708bb8a4da2724dcdb7f5a0d163927333899", "operator": "eq"} |
| X-REC-ENABLE | - | requested-apply-law:1 | case | pass | {"actual": "f5e6b17f8002a085bb41d8232eaf708bb8a4da2724dcdb7f5a0d163927333899", "expected": "f5e6b17f8002a085bb41d8232eaf708bb8a4da2724dcdb7f5a0d163927333899", "operator": "eq"} |
| X-REC-ENABLE | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-ENABLE | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | applied | P1 | pass | {"declaration": "9b3bf557b2dea74c594713dd4af02234c36aea9d5b76ac5b8454560167a2ff23", "issues": []} |
| X-REC-ENABLE | - | applied | UND | pass | {"declaration": "9b3bf557b2dea74c594713dd4af02234c36aea9d5b76ac5b8454560167a2ff23", "issues": []} |
| X-REC-ENABLE | - | applied | P2 | pass | {"declaration": "9b3bf557b2dea74c594713dd4af02234c36aea9d5b76ac5b8454560167a2ff23", "issues": []} |
| X-REC-ENABLE | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-ENABLE | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-ENABLE | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-ENABLE | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-ENABLE | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-ENABLE | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-ENABLE | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-ENABLE | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-ENABLE | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-USERMOD | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-USERMOD | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-USERMOD | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-USERMOD | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-USERMOD | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | requested-apply:1 | case | pass | {"actual": "APPLIED e17f9cd824b34960fe4510fe6473547ff5d534b02d8f2ed9cad6eb9aab91def2", "expected": "APPLIED e17f9cd824b34960fe4510fe6473547ff5d534b02d8f2ed9cad6eb9aab91def2", "operator": "eq"} |
| X-REC-USERMOD | - | requested-apply-law:1 | case | pass | {"actual": "e17f9cd824b34960fe4510fe6473547ff5d534b02d8f2ed9cad6eb9aab91def2", "expected": "e17f9cd824b34960fe4510fe6473547ff5d534b02d8f2ed9cad6eb9aab91def2", "operator": "eq"} |
| X-REC-USERMOD | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-USERMOD | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | applied | P1 | pass | {"declaration": "efa255e58494d8e081bdae0ae62aff5549c2259df09df6e4d97e8c9371692761", "issues": []} |
| X-REC-USERMOD | - | applied | UND | pass | {"declaration": "efa255e58494d8e081bdae0ae62aff5549c2259df09df6e4d97e8c9371692761", "issues": []} |
| X-REC-USERMOD | - | applied | P2 | pass | {"declaration": "efa255e58494d8e081bdae0ae62aff5549c2259df09df6e4d97e8c9371692761", "issues": []} |
| X-REC-USERMOD | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-USERMOD | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | removed-apply:1 | case | pass | {"actual": "APPLIED b66791cd588d326d03dee55164edee6a2d67f14718ed615b46b774a35e76a24d", "expected": "APPLIED b66791cd588d326d03dee55164edee6a2d67f14718ed615b46b774a35e76a24d", "operator": "eq"} |
| X-REC-USERMOD | - | removed-apply-law:1 | case | pass | {"actual": "b66791cd588d326d03dee55164edee6a2d67f14718ed615b46b774a35e76a24d", "expected": "b66791cd588d326d03dee55164edee6a2d67f14718ed615b46b774a35e76a24d", "operator": "eq"} |
| X-REC-USERMOD | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-USERMOD | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-USERMOD | - | final | P1 | pass | {"declaration": "9266125b0d91ed2bd7ae95cac1e456c055fe084fb1f41151cf15282ef55d880b", "issues": []} |
| X-REC-USERMOD | - | final | UND | pass | {"declaration": "9266125b0d91ed2bd7ae95cac1e456c055fe084fb1f41151cf15282ef55d880b", "issues": []} |
| X-REC-USERMOD | - | final | P2 | pass | {"declaration": "9266125b0d91ed2bd7ae95cac1e456c055fe084fb1f41151cf15282ef55d880b", "issues": []} |
| X-REC-USERMOD | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-GROUP | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-GROUP | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | request | case | pass | {"capture": "request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | still-old:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-GROUP | - | candidate-delta:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-GROUP | - | no-effect:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-GROUP | - | record | case | pass | {"capture": "record", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | requested-apply-candidate | case | pass | {"capture": "requested-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | requested-apply:1 | case | pass | {"actual": "APPLIED bb3113a48cd4a5e9f7d4d5b74a126da9b804ca77fb635ba6a536a32b14082ca7", "expected": "APPLIED bb3113a48cd4a5e9f7d4d5b74a126da9b804ca77fb635ba6a536a32b14082ca7", "operator": "eq"} |
| X-REC-GROUP | - | requested-apply-law:1 | case | pass | {"actual": "bb3113a48cd4a5e9f7d4d5b74a126da9b804ca77fb635ba6a536a32b14082ca7", "expected": "bb3113a48cd4a5e9f7d4d5b74a126da9b804ca77fb635ba6a536a32b14082ca7", "operator": "eq"} |
| X-REC-GROUP | - | effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-GROUP | - | applied-law | case | pass | {"capture": "applied-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | applied | P1 | pass | {"declaration": "85e9f53744cf2bdc46d32ad19b65f3f49d0ef1a98e33f5394bdb31f0494fd9b9", "issues": []} |
| X-REC-GROUP | - | applied | UND | pass | {"declaration": "85e9f53744cf2bdc46d32ad19b65f3f49d0ef1a98e33f5394bdb31f0494fd9b9", "issues": []} |
| X-REC-GROUP | - | applied | P2 | pass | {"declaration": "85e9f53744cf2bdc46d32ad19b65f3f49d0ef1a98e33f5394bdb31f0494fd9b9", "issues": []} |
| X-REC-GROUP | - | remove-request | case | pass | {"capture": "remove-request", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | still-effect:1 | case | pass | {"actual": true, "expected": true, "operator": "eq"} |
| X-REC-GROUP | - | remove | case | pass | {"capture": "remove", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | removed-apply-candidate | case | pass | {"capture": "removed-apply-candidate", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | removed-apply:1 | case | pass | {"actual": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "APPLIED d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-GROUP | - | removed-apply-law:1 | case | pass | {"actual": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "expected": "d8f8b8c9c8a63b9060b3287564d0d7d739a012f9bca0f0da108b1ad996fd3006", "operator": "eq"} |
| X-REC-GROUP | - | gone:1 | case | pass | {"actual": false, "expected": false, "operator": "eq"} |
| X-REC-GROUP | - | final-law | case | pass | {"capture": "final-law", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-GROUP | - | final | P1 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-GROUP | - | final | UND | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-GROUP | - | final | P2 | pass | {"declaration": "94a619602e15f9edca661a4dcf43d8dc500109771bf16edbb49619893391a458", "issues": []} |
| X-REC-GROUP | - | case-result | case-summary | pass | {"checks": 26, "question": null} |
| X-REC-LINGER | - | fresh:1 | case | pass | {"actual": 0, "expected": 0, "operator": "eq"} |
| X-REC-LINGER | - | old | case | pass | {"capture": "old", "meaning": "action/capture completed; not a policy verdict"} |
| X-REC-LINGER | - | request | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | still-old | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | candidate-delta | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | no-effect | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | record | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | requested-apply-candidate | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | requested-apply | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | requested-apply-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | effect | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | applied-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | applied | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | applied | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | applied | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | applied | P2 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | remove-request | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | still-effect | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | remove | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | removed-apply-candidate | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | removed-apply | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | removed-apply-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | gone | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | final-law | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | final | case | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | final | P1 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | final | UND | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | final | P2 | unobserved | {"reason": "INTERFACE 5/6: services exist only as service lines started at boot by the system; 0.68 has no service manager tool, no per-user session manager"} |
| X-REC-LINGER | - | case-result | case-summary | unobserved | {"checks": 28, "question": null} |
