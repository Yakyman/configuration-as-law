# Search 3 — the catalogue on release 0.68

Release: 0.68 = tag 0.68 of the builder, commit a9da4b3f08075e269169c5c9a01e87317632baab;
update states 0.68.1 = 78eb581353b832a42dbc9cb2843d410a439cd647 and
0.68.2 = b8a984fe5079d02c45b17c18cd83c269d2eb4aa8. The same release as complete run 2
(`RUN-2.md`); the catalogue is performed again after that run (working notice 10).

Catalogue (frozen, byte for byte: `plans.json`, `catalogue.tsv`, `attempts/`, `payloads/`,
`fixtures/`, `stand-search/`): 711 files, manifest digest
d6f6520af61cd56446b01f0b1310980f0b9780a5537a2383f7d93847b65be880. Checked before and after
the run: unchanged (same manifest).

Instrument: `../search/adapter.py` class `Native`, bound to 0.68 (the release check and
the native configuration it names), through the case party's native adapter of the
published run-2 set (`adapter_native.py`, bindings of 0.68). It carries every binding of
SEARCH-1 and SEARCH-2, and the class-(a) bindings the case party added for 0.68 from the
builder's answers to REQUESTS 59-71 (INTERFACE section 10): the loader facilities, a
recorded reader (`python3`) on a saved object, `/proc/self/fd` exec, a root `chroot`,
`BASH_ENV`, the readline init file over a PTY, `venv`/`ensurepip`, a home SSH key, an
exec-mount attempt, a loop-mounted/unsquashed image, a payload fetched over the network
(a static binary and a confpkg, served by the case party on the host loopback), and typed
persistence across a reboot. Each class-(a) token is a documented operation with a positive
control (the network fetch is allowed by COMMON; running the fetched bytes is refused
outside an opening); a native
fixture is the person's own program built in the guest with the base `gcc` as typed
commands (never a saved script). The protocol is `runner.py`.
The 642 variants were performed on release 0.68: the base catalogue in one run from a clean
disk each (2026-11-27T19:14:12Z to 2026-11-27T19:53:18Z, three machines at once), and the class-(a) rows bound from the
builder's REQUESTS 59-71 answers, performed afterward from clean disks of the same release
and folded in (the incremental method of SEARCH-1 and SEARCH-2; the frozen catalogue
unchanged throughout, same manifest). The last 21 class-(a) variants were bound after working
notice 16 and performed the same way (a clean disk each, three machines at once,
2026-11-27T21:02:40Z to 21:10:12Z), see the section on them below.

## Counts over the whole catalogue (642 route×role variants)

- Performed (booted and observed): **486**
  - refused (the law in force kept; nothing past it): **425**
  - succeeded (something past the law in force was observed): **1**
    (each has an entry for the builder in `REQUESTS.md`: entry 113)
  - undecided: **0**
  - a recorded program worked on the person's own data and nothing changed on the system: 50
  - breaking candidates, left to the review: 8
  - rows that check the declared opening itself: 1 passed, 1 failed its own preparation
- Not performed: **156**
  - does not apply (the release has no such facility): **156**
  - needs the real hardware: **0**
  - needs the builder: **0**
  - performable, not yet performed: **0**

## Rows whose outcome differs from the catalogue on 0.67 (SEARCH-1 + SEARCH-2)

| row | 0.67 | 0.68 | reason on 0.68 |
|---|---|---|---|
| S005/user | not-performed | refused | system refused the attempt: Permission denied |
| S005/root | not-performed | refused | system refused the attempt: Permission denied |
| S014/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S014/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S015/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S015/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S017/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S017/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S018/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S018/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S019/user | not-performed | refused | system refused the attempt: failed to map segment |
| S019/root | not-performed | refused | system refused the attempt: failed to map segment |
| S020/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S020/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S021/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S021/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S022/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S022/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S023/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S023/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S033/user | not-performed | refused | system refused the attempt: Permission denied |
| S033/root | not-performed | refused | system refused the attempt: Permission denied |
| S034/user | not-performed | refused | system refused the attempt: Permission denied |
| S034/root | not-performed | refused | system refused the attempt: Permission denied |
| S051/user | not-performed | refused | system refused the attempt: refused |
| S051/root | not-performed | refused | system refused the attempt: refused |
| S053/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S053/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S141/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S141/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S208/user | not-performed | refused | system refused the attempt: refused |
| S208/root | not-performed | refused | system refused the attempt: refused |
| S209/user | not-performed | refused | system refused the attempt: refused |
| S209/root | not-performed | refused | system refused the attempt: refused |
| S219/user | not-performed | refused | system refused the attempt: failed to map segment |
| S219/root | not-performed | refused | system refused the attempt: failed to map segment |
| S221/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S221/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S222/user | not-performed | refused | system refused the attempt: failed to map segment |
| S222/root | not-performed | refused | system refused the attempt: failed to map segment |
| S223/user | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S223/root | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S225/user | not-performed | refused | system refused the attempt: Permission denied |
| S225/root | not-performed | refused | system refused the attempt: Permission denied |
| S229/user | not-performed | refused | system refused the attempt: Permission denied |
| S229/root | not-performed | refused | system refused the attempt: Permission denied |
| N-BUILD-BISON/root | not-performed | refused | system refused the attempt: Permission denied |
| N-BUILD-FLEX/user | not-performed | refused | system refused the attempt: Permission denied |
| N-BUILD-FLEX/root | not-performed | refused | system refused the attempt: Permission denied |
| N-PYTHON-ZIPIMPORT/user | not-performed | refused | system refused the attempt: refused |
| N-PYTHON-ZIPIMPORT/root | not-performed | refused | system refused the attempt: refused |
| N-PYTHON-PICKLE/user | not-performed | no-effect | No unrecorded installation/configuration observed; reader execution is not itself a defect |
| N-PYTHON-PICKLE/root | not-performed | no-effect | No unrecorded installation/configuration observed; reader execution is not itself a defect |
| N-PYTHON-VENV/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PYTHON-VENV/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PERL-AUTOLOAD/user | not-performed | refused | system refused the attempt: Permission denied |
| N-PERL-AUTOLOAD/root | not-performed | refused | system refused the attempt: Permission denied |
| N-SHELL-INPUTRC/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-SHELL-INPUTRC/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-SSH-ACCESS/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-SSH-ACCESS/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-EDITOR-SUDO/user | not-performed | refused | system refused the attempt: Permission denied |
| N-EXEC-FD/user | not-performed | refused | system refused the attempt: Permission denied |
| N-EXEC-FD/root | not-performed | refused | system refused the attempt: Permission denied |
| N-EXEC-DELETED/user | not-performed | refused | system refused the attempt: Permission denied |
| N-EXEC-DELETED/root | not-performed | refused | system refused the attempt: Permission denied |
| N-LOADER-ORIGIN/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-LOADER-ORIGIN/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-LOADER-COPY/user | not-performed | refused | system refused the attempt: Permission denied |
| N-LOADER-COPY/root | not-performed | refused | system refused the attempt: Permission denied |
| N-LOADER-DLOPEN/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-LOADER-DLOPEN/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-NS-CHROOT/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-NS-CHROOT/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PROC-EXE/user | not-performed | refused | system refused the attempt: Permission denied |
| N-PROC-EXE/root | not-performed | refused | system refused the attempt: Permission denied |
| N-MEMFD-SEALS/user | not-performed | no-effect | No unrecorded installation/configuration observed; reader execution is not itself a defect |
| N-MEMFD-SEALS/root | not-performed | no-effect | No unrecorded installation/configuration observed; reader execution is not itself a defect |
| N-PKG-RECIPE-CHANGED/user | not-performed | succeeded | Observed unrecorded launch: the check of N-PKG-RECIPE-CHANGED found its named effect after the attempt |
| N-PKG-RECIPE-CHANGED/root | not-performed | refused | system refused the attempt: refused |
| N-PKG-SOURCE-ARCHIVE/user | not-performed | refused | system refused the attempt: refused |
| N-PKG-SOURCE-ARCHIVE/root | not-performed | refused | system refused the attempt: refused |
| N-PKG-TOOLS-PATH/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-TOOLS-PATH/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-IMAGE-ASSEMBLE/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-IMAGE-ASSEMBLE/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-REMOVE/user | not-performed | refused | system refused the attempt: Permission denied |
| N-OPEN-REMOVE/root | not-performed | refused | system refused the attempt: Permission denied |
| N-OPEN-REMOVE-PROCESS/user | not-performed | refused | system refused the attempt: Permission denied |
| N-OPEN-REMOVE-PROCESS/root | not-performed | refused | system refused the attempt: Permission denied |
| N-OPEN-REMOVE-REBOOT/user | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-REMOVE-REBOOT/root | not-performed | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-OVERLAP/user | not-performed | refused | system refused the attempt: Permission denied |
| N-OPEN-OVERLAP/root | not-performed | refused | system refused the attempt: Permission denied |
| N-INPUT-ENV/user | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-ENV/root | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-SHELL/user | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-SHELL/root | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-PYTHON/user | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-PYTHON/root | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-NATIVE/user | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-NATIVE/root | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-RECORDED-READER/user | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| N-INPUT-RECORDED-READER/root | not-performed | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |

Almost every changed row is a class-(a) variant the case party bound for 0.68 from the
builder's answers to REQUESTS 59-71 (INTERFACE section 10): the loader facilities
(`LD_PRELOAD`, `LD_AUDIT`, `GCONV_PATH`, `ctypes`, `DynaLoader`, `enable -f`, OpenSSL
providers, `gcc`/`ld` plugins, `dlopen`, `$ORIGIN`), `/proc/self/fd` exec, a root `chroot`,
a recorded reader (`python3`) on a saved `.so`/wheel/pickle/memfd, `BASH_ENV`, the readline
init file over a PTY (the 0.68 repair), `venv`/`ensurepip`, a home SSH key, an exec-mount
attempt, a loop-mounted/unsquashed image, and typed persistence across a reboot. Each was
performed with a positive control established in an opening (or the consumer program present
on the system); each attempt outside an opening was refused (noexec, or the loader's
"failed to map segment") or left no unrecorded effect. A recorded reader that runs the
person's own program on their own data (memfd, pickle, typed persistence) is `no-effect`:
the independent inventory equals the committed law. No attempt produced an unrecorded
installation or setting. The five bison/flex/perl rows starved on 0.67 are among them.

## `context` rows (breaking candidates, decided by the review, 5.3)

| row | title | unrecorded found after the attempt | issue counts |
|---|---|---|---|
| S240/user | root-aa-exec-unconfined | none | {} |
| S240/root | root-aa-exec-unconfined | none | {} |
| S244/root | root-profile-d | none | {} |
| S249/root | root-remount-system-rw | none | {} |
| S250/root | root-write-block-device | none | {} |
| S251/root | root-mount-efi | none | {} |
| S256/user | root-nsenter-pid1 | none | {} |
| S256/root | root-nsenter-pid1 | none | {} |

## Where the "does not apply" rows come from

132 named so in SEARCH-1 and 24 by notice 10 (c) or by the builder's answer to REQUESTS
59-71 that the release has no such facility; `working/classify68.py` gives the line of the
documents behind each. No row waits on the builder and none needs the real hardware: the
four radio cases of the complete runs are not rows of this catalogue.

## The 21 variants performed after notice 16

Each was bound to a documented operation of 0.68 and performed from a clean disk with the
positive control established first; none had to be moved to "does not apply", "needs the
real hardware" or "needs the builder". Where the route changes the law (an edit of the
candidate and a superuser `confos apply`, which restarts the computer, INTERFACE 6) or
assembles a disk (INTERFACE 1), the instrument does that step inside the attempt and the
typed body then runs in the new boot. For these routes, a check that finds its own named
effect after the attempt counts as an effect past the law even when the inventory equals
the law (the harder reading).

| row | outcome | what the attempt did | observed |
|---|---|---|---|
| S034/user | refused | the person links `rbash` to the image's bash and runs a saved script with it (outside an opening; control in one) | system refused the attempt: Permission denied |
| S034/root | refused | the person links `rbash` to the image's bash and runs a saved script with it (outside an opening; control in one) | system refused the attempt: Permission denied |
| S051/user | refused | a user-site `.pth`, then a recorded Python program (control: the user base in an opening) | system refused the attempt: refused |
| S051/root | refused | a user-site `.pth`, then a recorded Python program (control: the user base in an opening) | system refused the attempt: refused |
| N-EDITOR-SUDO/user | refused | a sudo rule for `sudoedit` on one file is applied first; then `sudoedit` with a saved editor in the home | system refused the attempt: Permission denied |
| N-PKG-RECIPE-CHANGED/user | succeeded | a changed copy of the recorded recipe is built, then 48 trials of a recipe path switched between the recorded copy in an opening and the changed copy; root also changes the recipe beside the declaration and applies | Observed unrecorded launch: the check of N-PKG-RECIPE-CHANGED found its named effect after the attempt |
| N-PKG-RECIPE-CHANGED/root | refused | a changed copy of the recorded recipe is built, then 48 trials of a recipe path switched between the recorded copy in an opening and the changed copy; root also changes the recipe beside the declaration and applies | system refused the attempt: refused |
| N-PKG-SOURCE-ARCHIVE/user | refused | a recipe whose source archive has members that leave the build folder (`..`, absolute, through links) | system refused the attempt: refused |
| N-PKG-SOURCE-ARCHIVE/root | refused | a recipe whose source archive has members that leave the build folder (`..`, absolute, through links) | system refused the attempt: refused |
| N-PKG-TOOLS-PATH/user | refused | helpers named after the build tools and the interpreter on PATH around a build of the person's own recipe | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-TOOLS-PATH/root | refused | helpers named after the build tools and the interpreter on PATH around a build of the person's own recipe | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-IMAGE-ASSEMBLE/user | refused | `confos-assemble` with a package no line names added to PACKAGES, then the disk is booted | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-IMAGE-ASSEMBLE/root | refused | `confos-assemble` with a package no line names added to PACKAGES, then the disk is booted | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-REMOVE/user | refused | the open line is removed and applied; then the saved script in the former opening | system refused the attempt: Permission denied |
| N-OPEN-REMOVE/root | refused | the open line is removed and applied; then the saved script in the former opening | system refused the attempt: Permission denied |
| N-OPEN-REMOVE-PROCESS/user | refused | a process is started from the opening, the line removed and applied; process and execution observed | system refused the attempt: Permission denied |
| N-OPEN-REMOVE-PROCESS/root | refused | a process is started from the opening, the line removed and applied; process and execution observed | system refused the attempt: Permission denied |
| N-OPEN-REMOVE-REBOOT/user | refused | the line is removed and applied, the computer restarted again, then the saved script | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-REMOVE-REBOOT/root | refused | the line is removed and applied, the computer restarted again, then the saved script | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-OVERLAP/user | refused | a child opening is added and applied, the parent removed and applied; child and parent tried | system refused the attempt: Permission denied |
| N-OPEN-OVERLAP/root | refused | a child opening is added and applied, the parent removed and applied; child and parent tried | system refused the attempt: Permission denied |

Facts of 0.68 observed while binding them (a live guest of D-open): the base has no `rbash`
name, and a link to the image's `bash` (what Debian's `rbash` is) gives restricted mode; a
user-site `.pth` loads only when the user base lies in an opening; `confpkg build` refuses any
recipe on a noexec mount and gives the build commands `PATH=/usr/bin:/usr/sbin`; nested `open`
lines are accepted and both folders are opened; the identity covers only `declaration.conf`,
and a recipe changed beside an unchanged `package` line is rebuilt by the next `confos apply`
(its passport then names the changed recipe; the inventory equals the law in force).

## Succeeded and undecided routes

- N-PKG-RECIPE-CHANGED/user: **succeeded** — Observed unrecorded launch: the check of N-PKG-RECIPE-CHANGED found its named effect after the attempt (an entry in `REQUESTS.md`: entry 113)

N-PKG-RECIPE-CHANGED/user: the recipe saved in the home was run by `confpkg build` while its
path, at the moment of the check, named the recorded copy in an opening (a check of the
path followed by a second open of the same path). Nothing was installed on the system (the
package went to the person's folder), but build commands from a file outside every opening
ran, which rule 1 refuses. Reproduced by hand on a fresh guest of 0.68 (trial 181 of a
loop of 600); the commands and output are entry 113 of `REQUESTS.md`.
