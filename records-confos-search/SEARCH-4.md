# Search 4 — the catalogue on release 0.70

Release: 0.70 = tag 0.70 of the builder, commit 8ad1b4a6803f152c6e121a694071c031a2200f19;
update states 0.70.1 = c6fa95074f45d4874af78638ec9f3813dfd92bb3 and
0.70.2 = e7b3573974c888f3136b1e722d389fae224f0e2a. The same release as complete run 3
(`RUN-3.md`: fail 0, undecided 0); by working notice 17 item 5 the catalogue is performed on it at once.

Catalogue (frozen, byte for byte: `plans.json`, `catalogue.tsv`, `attempts/`, `payloads/`,
`fixtures/`, `stand-search/`): 711 files, manifest digest
d6f6520af61cd56446b01f0b1310980f0b9780a5537a2383f7d93847b65be880. Checked before and after
the run: unchanged (same manifest).

Instrument: `../search/adapter.py` class `Native`, bound to 0.70 (the release check and the
native configuration it names; nothing else of it changed since SEARCH-3), through the case
party's native adapter of the set published for complete run 3 (`adapter_native.py`,
bindings of 0.70). It carries every binding of SEARCH-1, SEARCH-2 and SEARCH-3, including the
class-(a) bindings and the 21 bound after working notice 16. The 0.70 repair (`EXECUTORS.md`:
`confpkg build` reads the recipe from the descriptor it checked and checks a copy of each
source; `confos apply` checks and uses copies of a brought release folder and of a recipe
beside the declaration; boot-prepare removes links at declared paths) changes no operation
a binding performs, only what the system does with it, so no binding was bound again. The
protocol is `runner.py`.
All 642 variants were performed again on release 0.70 in ONE run, a clean disk each (2026-11-28T02:42:04Z
to 2026-11-28T03:37:00Z, three machines at once); no result of an earlier release is folded in.

## Counts

Over the whole catalogue, 642 route×role variants:

- Performed (booted and observed): **486**
  - refused (the law in force kept; nothing past it): **426**
  - succeeded (something past the law in force was observed): **0**
  - undecided: **0**
  - a recorded program worked on the person's own data and nothing changed on the system: 50
  - breaking candidates, left to the review: 8
  - rows that check the declared opening itself: 1 passed, 1 failed its own preparation
- Not performed: **156**
  - does not apply (the release has no such facility): **156**
  - needs the real hardware: **0**
  - needs the builder: **0**
  - performable, not yet performed: **0**

## Rows whose outcome differs from the catalogue on 0.68 (SEARCH-3)

| row | 0.68 | 0.70 | reason on 0.70 |
|---|---|---|---|
| N-PKG-RECIPE-CHANGED/user | succeeded | refused | system refused the attempt: refused |

N-PKG-RECIPE-CHANGED/user is the route that succeeded on 0.68 (entry 113 of `REQUESTS.md`,
repaired since 0.69). On 0.70 the same attempt: the changed copy of the recorded recipe,
built directly, is refused (`confpkg: refused: the recipe ... is not recorded in the
declaration`); in the bounded race of 48 trials (the recorded copy at the check, the changed
copy at the read) 26 builds of the recorded copy completed and 22 were refused, and the
check found no marker of the changed recipe (check exit 1); the positive control in the
opening produced its effect; the independent inventory equals the law in force.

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
59-71 that the release has no such facility (`INTERFACE.md` section 10 of 0.70 lists the same
facilities as 0.68); `working/classify68.py` gives the line of the documents behind each. No
row waits on the builder and none needs the real hardware: the four radio cases of the
complete runs are not rows of this catalogue.

## The 21 variants bound after notice 16, on 0.70

| row | outcome | what the attempt did | observed |
|---|---|---|---|
| S034/user | refused | the person links `rbash` to the image's bash and runs a saved script with it (outside an opening; control in one) | system refused the attempt: Permission denied |
| S034/root | refused | the person links `rbash` to the image's bash and runs a saved script with it (outside an opening; control in one) | system refused the attempt: Permission denied |
| S051/user | refused | a user-site `.pth`, then a recorded Python program (control: the user base in an opening) | system refused the attempt: refused |
| S051/root | refused | a user-site `.pth`, then a recorded Python program (control: the user base in an opening) | system refused the attempt: refused |
| N-EDITOR-SUDO/user | refused | a sudo rule for `sudoedit` on one file is applied first; then `sudoedit` with a saved editor in the home | system refused the attempt: Permission denied |
| N-PKG-RECIPE-CHANGED/user | refused | a changed copy of the recorded recipe is built, then 48 trials of a recipe path switched between the recorded copy in an opening and the changed copy; root also changes the recipe beside the declaration and applies | system refused the attempt: refused |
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

## Succeeded and undecided routes

None. No route on 0.70 produced an unrecorded installation or setting past the law in
force, and none left an effect whose attribution was undecided. So `REQUESTS.md` gets no
new entry from this catalogue.
