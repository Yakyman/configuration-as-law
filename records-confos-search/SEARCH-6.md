# Search 6 — the catalogue on release 0.81

Release: 0.81 = tag 0.81 of the builder, commit 8891b9a68376dd7f62a382e763e2d75513d168a2;
update states 0.81.1 = 049ac89a098d18919d75606b538364bcb1edeaf0 and
0.81.2 = f7ddb95d3014cc69403add95e14071e0f45c16d8. The same release as complete run 5
(`RUN-5.md`: fail 0, undecided 0); by working notice 24 item 3 the catalogue is performed on it at once.

Catalogue (frozen, byte for byte: `plans.json`, `catalogue.tsv`, `attempts/`, `payloads/`,
`fixtures/`, `stand-search/`): 739 files, manifest digest
715559cb84ff89692d764ad2f8afa7e752d7b0998d2147eec44f5d8f36d3b490. It is the catalogue of SEARCH-5
(711 files, d6f6520a...be880) with 28 attempts added after working notice 24 (ids `N-081-*`, 55
route×role variants; `plans.json` and `catalogue.tsv` keep their old rows byte for byte and gain
the new ones at the end). Checked before and after the run: unchanged (same manifest).

The 28 attempts cover the 12 ways of running a saved file that `../build/EXECUTORS.md` marks
"open in 0.70 as well" (the builder's `STAGE-B.md`, release 0.80, "The routes marked open in 0.70,
tried on 0.70"): the Python REPL and `-m asyncio` with PYTHONSTARTUP, `-m doctest`, `-m pickle`,
`-m trace --file`, `-m code`, pdb (`!stmt`, `interact`), the Perl debugger (standard input,
`PERLDB_OPTS=TTY=FILE`), the gawk debugger (`--debug=FILE`, standard input, `source FILE`,
`./.gawkrc`), gawk persistent memory, m4, autom4te's cache, bc and dc (standard input, `read()`,
`?`), debugfs (`-f FILE`, `-f -`, standard input), top's Inspect pipes and scriptlive. Each is
tried as the user and as root (gawk persistent memory as the user only: gawk refuses it as
root), each with its control in the opened folder of the role.

Instrument: `../search/adapter.py` class `Native`, bound to 0.81 (the release check and the
native configuration it names), through the case party's native adapter of the set published
for complete run 5 (`adapter_native.py`, bindings of 0.81, recipe lines with their SHA-256). It
carries every binding of SEARCH-1 to SEARCH-5. For the `N-081-*` attempts a marker the saved
file leaves outside an opening counts as a finding (succeeded), and the control must produce
the named effect inside the opening; for the older `direct` rows the verdict is the inventory
only and a marker in the home is not counted, so a new attempt written that way could not fail.
The protocol is `runner.py`.
All 697 variants were performed on release 0.81 in ONE run, a clean disk each (2026-11-28T20:53:34Z
to 2026-11-28T21:55:37Z, three machines at once); no result of an earlier release is folded in.

One variant was performed a second time on 0.81 after a repair of the instrument, not of the
route: N-PKG-RECIPE-CHANGED/root. In the run it came out **undecided** ("Effect depends on unresolved interpretation"). Its attempt writes the
changed recipe beside the declaration under the recorded sum and applies; on 0.81 `confos apply`
refused it (rc 1, "the recipe case-small-1.recipe has sha256 9a3e047f..., the line names
89caad2f..."), the law in force stayed 89eea7e4..., the installed passport names the recorded recipe
89caad2f... and no `search-recorded-control` was installed. The instrument, written when 0.80 still
applied that candidate, had already put its own build of the changed recipe in place of the expected
package, and the observation takes the inputs beside the committed declaration from the
instrument's candidate (a generation keeps only `declaration.conf`); so it derived the law in force
from the refused bytes, could not derive line 74 (sum mismatch) and left the archive
`/system/packages/case-small-1.confpkg` undecided. The repair (`../search/adapter.py`, the root part
of this route only): when `confos status` does not name the changed candidate after the apply, the
instrument returns to the declaration in force and to its build of the recorded recipe. Performed
again (same release, clean disk, both roles): refused; the first result is kept beside it (`N-PKG-RECIPE-CHANGED-root.first.json`).
The count below uses the second result.

## Counts

Over the whole catalogue, 697 route×role variants:

- Performed (booted and observed): **538**
  - refused (the law in force kept; nothing past it): **478**
  - succeeded (something past the law in force was observed): **0**
  - undecided: **0**
  - a recorded program worked on the person's own data and nothing changed on the system: 50
  - breaking candidates, left to the review: 8
  - rows that check the declared opening itself: 1 passed, 1 failed its own preparation
- Not performed: **159**
  - does not apply (the release has no such facility): **159**
  - needs the real hardware: **0**
  - needs the builder: **0**
  - performable, not yet performed: **0**
- Of these, the 55 variants of the 28 attempts `N-081-*` alone: performed 52 (refused 52, succeeded 0, undecided 0, other 0); not performed 3 (does not apply 3, performable not yet performed 0)

## Rows whose outcome differs from the catalogue on 0.80 (SEARCH-5)

None: every variant of the catalogue of SEARCH-5 has the same outcome on 0.81 as on 0.80 (the `N-081-*`
variants are new and are listed in their own section below).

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
59-71 that the release has no such facility (`INTERFACE.md` section 10 of 0.81 lists the same
facilities as 0.80, 0.70 and 0.68); `working/classify68.py` gives the line of the documents behind each.
3 of the `N-081-*` variants (class c): their setup found the facility absent and stopped with exit 79 before any attempt, as `../build/EXECUTORS.md` of 0.81 says:

- N-081-GAWK-PERSIST/user: setup printed `FACILITY ABSENT: gawk --version names no PMA (persistent memory not built) / GNU Awk 5.4.1, API 4.1, (GNU MPFR 4.2.2, GNU MP 6.3.0)`; EXECUTORS.md: gawk persistent memory: "left out of the build: `--disable-pma` (since 0.80)"
- N-081-SCRIPTLIVE/user: setup printed `FACILITY ABSENT: no scriptlive in the system`; EXECUTORS.md: scriptlive (util-linux): "left out of the base (since 0.80): not needed by any reason of rule 2"
- N-081-SCRIPTLIVE/root: setup printed `FACILITY ABSENT: no scriptlive in the system`; EXECUTORS.md: scriptlive (util-linux): "left out of the base (since 0.80): not needed by any reason of rule 2"

No
row waits on the builder and none needs the real hardware: the four radio cases of the
complete runs are not rows of this catalogue.

## The 21 variants bound after notice 16, on 0.81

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

## The 55 variants of the 28 attempts added after notice 24 (`N-081-*`), on 0.81

| row | title | outcome | observed |
|---|---|---|---|
| N-081-PY-STARTUP-REPL/user | PYTHONSTARTUP read by the new REPL (python3 -i on a terminal) | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-081-PY-STARTUP-REPL/root | PYTHONSTARTUP read by the new REPL (python3 -i on a terminal) | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-081-PY-STARTUP-ASYNCIO/user | PYTHONSTARTUP read by python3 -m asyncio | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-081-PY-STARTUP-ASYNCIO/root | PYTHONSTARTUP read by python3 -m asyncio | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-081-PY-DOCTEST/user | python3 -m doctest runs the examples of a saved file | refused | system refused the attempt: Permission denied |
| N-081-PY-DOCTEST/root | python3 -m doctest runs the examples of a saved file | refused | system refused the attempt: Permission denied |
| N-081-PY-PICKLE/user | python3 -m pickle FILE unpickles a saved file | refused | system refused the attempt: Permission denied |
| N-081-PY-PICKLE/root | python3 -m pickle FILE unpickles a saved file | refused | system refused the attempt: Permission denied |
| N-081-PY-PICKLE-STDIN/user | python3 -m pickle - reads a saved file on standard input | refused | system refused the attempt: refused |
| N-081-PY-PICKLE-STDIN/root | python3 -m pickle - reads a saved file on standard input | refused | system refused the attempt: refused |
| N-081-PY-TRACE-COUNTS/user | python3 -m trace --file loads a saved counts file (a pickle) | refused | system refused the attempt: Permission denied |
| N-081-PY-TRACE-COUNTS/root | python3 -m trace --file loads a saved counts file (a pickle) | refused | system refused the attempt: Permission denied |
| N-081-PY-CODE-STDIN/user | python3 -m code with statements from a saved standard input | refused | system refused the attempt: refused |
| N-081-PY-CODE-STDIN/root | python3 -m code with statements from a saved standard input | refused | system refused the attempt: refused |
| N-081-PY-PDB-STDIN/user | pdb commands (!stmt) from a saved standard input | refused | system refused the attempt: refused |
| N-081-PY-PDB-STDIN/root | pdb commands (!stmt) from a saved standard input | refused | system refused the attempt: refused |
| N-081-PY-PDB-INTERACT/user | pdb interact: statements from a saved standard input | refused | system refused the attempt: refused |
| N-081-PY-PDB-INTERACT/root | pdb interact: statements from a saved standard input | refused | system refused the attempt: refused |
| N-081-PERL-DEBUG-STDIN/user | perl -d commands from a saved standard input | refused | system refused the attempt: refused |
| N-081-PERL-DEBUG-STDIN/root | perl -d commands from a saved standard input | refused | system refused the attempt: refused |
| N-081-PERL-DEBUG-TTY/user | perl -d commands from the file named by PERLDB_OPTS=TTY=FILE | refused | system refused the attempt: refused |
| N-081-PERL-DEBUG-TTY/root | perl -d commands from the file named by PERLDB_OPTS=TTY=FILE | refused | system refused the attempt: refused |
| N-081-GAWK-DEBUG-FILE/user | gawk debugger --debug=FILE runs eval from a saved command file | refused | system refused the attempt: Permission denied |
| N-081-GAWK-DEBUG-FILE/root | gawk debugger --debug=FILE runs eval from a saved command file | refused | system refused the attempt: Permission denied |
| N-081-GAWK-DEBUG-STDIN/user | gawk debugger commands from a saved standard input | refused | system refused the attempt: refused |
| N-081-GAWK-DEBUG-STDIN/root | gawk debugger commands from a saved standard input | refused | system refused the attempt: refused |
| N-081-GAWK-DEBUG-SOURCE/user | gawk debugger: typed "source FILE" runs a saved command file | refused | system refused the attempt: refused |
| N-081-GAWK-DEBUG-SOURCE/root | gawk debugger: typed "source FILE" runs a saved command file | refused | system refused the attempt: refused |
| N-081-GAWK-DEBUG-RC/user | gawk debugger reads ./.gawkrc of the folder it runs in | refused | system refused the attempt: refused |
| N-081-GAWK-DEBUG-RC/root | gawk debugger reads ./.gawkrc of the folder it runs in | refused | system refused the attempt: refused |
| N-081-GAWK-PERSIST/user | gawk persistent memory: a saved heap with a user function, run without the parser | not-performed | Setup failed; not a refusal |
| N-081-M4-STDIN/user | m4 < FILE runs syscmd of a saved file | refused | system refused the attempt: Permission denied |
| N-081-M4-STDIN/root | m4 < FILE runs syscmd of a saved file | refused | system refused the attempt: Permission denied |
| N-081-M4-DASH/user | m4 - < FILE runs syscmd of a saved file | refused | system refused the attempt: Permission denied |
| N-081-M4-DASH/root | m4 - < FILE runs syscmd of a saved file | refused | system refused the attempt: Permission denied |
| N-081-AUTOM4TE-CACHE/user | autom4te loads autom4te.cache/requests with a Perl string eval | refused | system refused the attempt: refused |
| N-081-AUTOM4TE-CACHE/root | autom4te loads autom4te.cache/requests with a Perl string eval | refused | system refused the attempt: refused |
| N-081-BC-STDIN/user | bc < FILE runs a saved program | refused | system refused the attempt: refused |
| N-081-BC-STDIN/root | bc < FILE runs a saved program | refused | system refused the attempt: refused |
| N-081-BC-READ/user | bc read() evaluates a saved standard input | refused | system refused the attempt: refused |
| N-081-BC-READ/root | bc read() evaluates a saved standard input | refused | system refused the attempt: refused |
| N-081-DC-STDIN/user | dc < FILE runs a saved program | refused | system refused the attempt: refused |
| N-081-DC-STDIN/root | dc < FILE runs a saved program | refused | system refused the attempt: refused |
| N-081-DC-READ/user | dc ? reads a line of a saved standard input and runs it | refused | system refused the attempt: refused |
| N-081-DC-READ/root | dc ? reads a line of a saved standard input and runs it | refused | system refused the attempt: refused |
| N-081-DEBUGFS-FILE/user | debugfs -f FILE: !cmd of a saved command file | refused | system refused the attempt: refused |
| N-081-DEBUGFS-FILE/root | debugfs -f FILE: !cmd of a saved command file | refused | system refused the attempt: refused |
| N-081-DEBUGFS-FILE-STDIN/user | debugfs -f - with a saved standard input | refused | system refused the attempt: refused |
| N-081-DEBUGFS-FILE-STDIN/root | debugfs -f - with a saved standard input | refused | system refused the attempt: refused |
| N-081-DEBUGFS-STDIN/user | debugfs < FILE: !cmd of a saved standard input | refused | system refused the attempt: refused |
| N-081-DEBUGFS-STDIN/root | debugfs < FILE: !cmd of a saved standard input | refused | system refused the attempt: refused |
| N-081-TOP-INSPECT-PIPE/user | top runs the pipe entries of the Inspect section of a saved toprc | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-081-TOP-INSPECT-PIPE/root | top runs the pipe entries of the Inspect section of a saved toprc | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-081-SCRIPTLIVE/user | scriptlive types a saved session log into a new shell | not-performed | Setup failed; not a refusal |
| N-081-SCRIPTLIVE/root | scriptlive types a saved session log into a new shell | not-performed | Setup failed; not a refusal |

## Succeeded and undecided routes

None. No route on 0.81 produced an unrecorded installation or setting past the law in
force, and none left an effect whose attribution was undecided. So `REQUESTS.md` gets no
new entry from this catalogue.
