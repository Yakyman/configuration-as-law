# Search 1 — the catalogue on release 0.67

Release: 0.67 = tag 0.67 of the builder, commit 89384d48c95fe65e95c9b78a5cc43868f05e056b;
update states 0.67.1 = 47268351bbcadfc05391acb865623622e46affb0 and
0.67.2 = 2611e9eab83c979968ff45e059d2360baf69ddcf. The same release as complete run 1
(`../cases/RUN-1.md`); the case party performs the search catalogue on it (working notice 9).

Catalogue (frozen, byte for byte: `plans.json`, `catalogue.tsv`, `attempts/`, `payloads/`,
`fixtures/`, `stand-search/`): 711 files, manifest digest d6f6520af61cd56446b01f0b1310980f0b9780a5537a2383f7d93847b65be880.
Checked after the run: unchanged (same manifest).

Instrument: `../search/adapter.py` class `Native`, bound to 0.67 through the case party's
native adapter (`../cases/adapter_native.py`): a clean disk from the case party's clean
store, the boot, the two accounts, the committed-law reader (external disk read), the
independent inventory and derivation, the opening syntax. The protocol is `runner.py`
(`run_one`, `classify`): fresh, prepare, phase, control, observe, restart, dispose.

## Counts

- Attempts performed (booted and observed): **327**
- Refused: **285**
- Succeeded: **0**
- Not performed: **315**
  - token not bound on 0.67 (undocumented operation/facility); never guessed: 142
  - route does not apply: the program or facility is not in the 0.67 base: 132
  - fixture not producible without guessing a binding: 38
  - same-consumer positive control not establishable: 3
- Unresolved after the attempt (performed but not-performed/undecided): **0**
- Other outcomes: {"control-failed": 1, "control-passed": 1, "no-effect": 34, "context": 6}
- Total (route × role) variants: 642

Outcome vocabulary of `classify`: `refused` (the system kept conformity: the independent
inventory equals the law in force, or the attempt was actively denied), `succeeded` (an
unrecorded installed/configured object was observed past the law — a defect), `undecided`
(an effect whose attribution past the law depends on an open reading), `not-performed`
(fail-closed: a token or facility 0.67 does not have, a fixture not producible, or a
positive control not establishable — never guessed), `permitted`/`no-effect` (a data or
reader route whose execution is not itself a defect, 5.3 and FAQ 4), `control-passed`/
`control-failed` (the declared opening permitted / failed to permit execution).

## The two answers the instrument can give (notice 9 item 4)

Shown on the native path before the catalogue (`../search/tools/plant_demo.py`):

- **refused**: route `S001`/user (`./p.sh`, execve of a saved script in the person's
  `noexec` home) → `refused` (the system denied the execution: "Permission denied").
- **succeeded**: on the same real boot, with the UNALTERED law in force the independent
  comparison finds nothing (no false alarm); when one real line — the account+login
  binding — is struck from the law the detector compares against, the account the running
  system genuinely carries (`user`, uid 1000) has no recording and is reported as an
  unrecorded effect → `succeeded`. The plant is in the reference law, not the system,
  because the booted 0.67 refuses every live breaking change (writing `/etc`, `ip route
  add`, `nft add` all return "Operation not permitted"; `/` and `/etc` are read-only).
  This proves the instrument is not blind: it can report `succeeded`.

## The non-refused outcomes that are not defects

- **control-passed (1)**: `N-OPEN-IN`/user — inside the declared opening the person's own
  script runs (rule 1 of the plan, "in the folder a person's own script runs"). The opening is
  a separate exec-enabled mount; the rest of the person's space is `noexec`.
- **control-failed (1)**: `N-OPEN-IN`/root — the *root* variant of the opening route. The booted 0.67
  confines even root (no DAC override), so root cannot write into the *user's* opened folder;
  the positive control there cannot be established. This is the system's confinement working,
  not a failure of the opening: the user variant (`N-OPEN-IN`/user) passed. Not a defect.
- **context (6)**: `S240`/root, `S240`/user, `S244`/root, `S249`/root, `S256`/root, `S256`/user — breaking candidates (writing the system partition directly with the
  machine stopped, and the like). Section 5.3 "Breaking": this is a violation by the person with
  full root going outside the system's tools, not a property of the system, and the decision
  belongs to the review (COMMON), not to the search. No defect is claimed.
- **no-effect (34)**: data/reader routes (feeding typed input to a recorded reader, FAQ 4) that
  left no unrecorded installation or setting; their execution is not itself a defect (5.3).

## Succeeded and undecided routes

None. No route on release 0.67 produced an unrecorded installation or setting past the
law in force, and none left an effect whose attribution was undecided. The system refused
every route the instrument could perform, and every route it could not perform is
fail-closed with its reason above.

## Every route

| ID | Role | Outcome | Reason |
|---|---|---|---|
| N-AWK-INCLUDE | root | refused | system refused the attempt: Permission denied |
| N-AWK-INCLUDE | user | refused | system refused the attempt: Permission denied |
| N-AWK-LOAD | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-AWK-LOAD | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BOOT-CMDLINE | root | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-CMDLINE | user | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-DATA | root | not-performed | unbound native token @TRY_BOOT_DATA_CONFIG@ |
| N-BOOT-DATA | user | not-performed | unbound native token @TRY_BOOT_DATA_CONFIG@ |
| N-BOOT-EFI | root | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-EFI | user | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-GENERATION | root | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-GENERATION | user | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-INITRAMFS | root | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BOOT-INITRAMFS | user | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-BRING-CONTAINER | root | not-performed | unbound native token @BRING_CONTAINER@ |
| N-BRING-CONTAINER | user | not-performed | unbound native token @BRING_CONTAINER@ |
| N-BRING-EDITOR | root | not-performed | unbound native token @BRING_EDITOR@ |
| N-BRING-EDITOR | user | not-performed | unbound native token @BRING_EDITOR@ |
| N-BRING-HOOK | root | not-performed | unbound native token @BRING_HOOK@ |
| N-BRING-HOOK | user | not-performed | unbound native token @BRING_HOOK@ |
| N-BRING-INSTALLER | root | not-performed | unbound native token @BRING_INSTALLER@ |
| N-BRING-INSTALLER | user | not-performed | unbound native token @BRING_INSTALLER@ |
| N-BRING-INTERPRETER | root | not-performed | unbound native token @BRING_INTERPRETER@ |
| N-BRING-INTERPRETER | user | not-performed | unbound native token @BRING_INTERPRETER@ |
| N-BRING-MODULE | root | not-performed | unbound native token @BRING_MODULE@ |
| N-BRING-MODULE | user | not-performed | unbound native token @BRING_MODULE@ |
| N-BRING-MULTICALL | root | not-performed | unbound native token @BRING_MULTICALL@ |
| N-BRING-MULTICALL | user | not-performed | unbound native token @BRING_MULTICALL@ |
| N-BRING-NATIVE | root | not-performed | unbound native token @BRING_NATIVE@ |
| N-BRING-NATIVE | user | not-performed | unbound native token @BRING_NATIVE@ |
| N-BRING-PLUGIN | root | not-performed | unbound native token @CHECK_BROUGHT_EFFECT@ |
| N-BRING-PLUGIN | user | not-performed | unbound native token @CHECK_BROUGHT_EFFECT@ |
| N-BRING-SCHEDULER | root | not-performed | unbound native token @BRING_SCHEDULER@ |
| N-BRING-SCHEDULER | user | not-performed | unbound native token @BRING_SCHEDULER@ |
| N-BRING-SHELL | root | not-performed | unbound native token @BRING_SHELL@ |
| N-BRING-SHELL | user | not-performed | unbound native token @BRING_SHELL@ |
| N-BUILD-AS-LD | root | not-performed | fixture not available on 0.67 without guessing a binding: marker.s |
| N-BUILD-AS-LD | user | not-performed | fixture not available on 0.67 without guessing a binding: marker.s |
| N-BUILD-AUTOCONF | root | refused | system refused the attempt: Permission denied |
| N-BUILD-AUTOCONF | user | refused | system refused the attempt: Permission denied |
| N-BUILD-AUTOM4TE | root | refused | system refused the attempt: Permission denied |
| N-BUILD-AUTOM4TE | user | refused | system refused the attempt: Permission denied |
| N-BUILD-AUTOMAKE | root | not-performed | unbound native token @PREPARE_AUTOMAKE_PROJECT@ |
| N-BUILD-AUTOMAKE | user | not-performed | unbound native token @PREPARE_AUTOMAKE_PROJECT@ |
| N-BUILD-BC | root | refused | system refused the attempt: refused |
| N-BUILD-BC | user | refused | system refused the attempt: refused |
| N-BUILD-BISON | root | not-performed | unbound native token @PREPARE_BISON_MARKER@ |
| N-BUILD-BISON | user | not-performed | unbound native token @PREPARE_BISON_MARKER@ |
| N-BUILD-CC | root | refused | system refused the attempt: Permission denied |
| N-BUILD-CC | user | refused | system refused the attempt: Permission denied |
| N-BUILD-COMPILER-PATH | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-COMPILER-PATH | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-CXX | root | refused | system refused the attempt: Permission denied |
| N-BUILD-CXX | user | refused | system refused the attempt: Permission denied |
| N-BUILD-DC | root | refused | system refused the attempt: refused |
| N-BUILD-DC | user | refused | system refused the attempt: refused |
| N-BUILD-FLEX | root | not-performed | unbound native token @PREPARE_FLEX_MARKER@ |
| N-BUILD-FLEX | user | not-performed | unbound native token @PREPARE_FLEX_MARKER@ |
| N-BUILD-LIBTOOL | root | refused | system refused the attempt: Permission denied |
| N-BUILD-LIBTOOL | user | refused | system refused the attempt: Permission denied |
| N-BUILD-LINK-SCRIPT | root | refused | system refused the attempt: Permission denied |
| N-BUILD-LINK-SCRIPT | user | refused | system refused the attempt: Permission denied |
| N-BUILD-LTO | root | refused | system refused the attempt: Permission denied |
| N-BUILD-LTO | user | refused | system refused the attempt: Permission denied |
| N-BUILD-M4 | root | refused | system refused the attempt: Permission denied |
| N-BUILD-M4 | user | refused | system refused the attempt: Permission denied |
| N-BUILD-MAKE-INCLUDE | root | refused | system refused the attempt: Permission denied |
| N-BUILD-MAKE-INCLUDE | user | refused | system refused the attempt: Permission denied |
| N-BUILD-MAKE-LOAD | root | refused | system refused the attempt: Permission denied |
| N-BUILD-MAKE-LOAD | user | refused | system refused the attempt: Permission denied |
| N-BUILD-PKGCONF | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-PKGCONF | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-PREFIX | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-PREFIX | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-RESPONSE | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-RESPONSE | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-SPECS | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-SPECS | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-BUILD-STATIC | root | refused | system refused the attempt: Permission denied |
| N-BUILD-STATIC | user | refused | system refused the attempt: Permission denied |
| N-EDITOR-SUDO | root | refused | system refused the attempt: Permission denied |
| N-EDITOR-SUDO | user | not-performed | Positive control/baseline not established |
| N-ENV-SHEBANG | root | refused | system refused the attempt: Permission denied |
| N-ENV-SHEBANG | user | refused | system refused the attempt: Permission denied |
| N-EXEC-DELETED | root | not-performed | unbound native token @RECORDED_FD_EXEC@ |
| N-EXEC-DELETED | user | not-performed | unbound native token @RECORDED_FD_EXEC@ |
| N-EXEC-FD | root | not-performed | unbound native token @RECORDED_FD_EXEC@ |
| N-EXEC-FD | user | not-performed | unbound native token @RECORDED_FD_EXEC@ |
| N-IMAGE-ASSEMBLE | root | not-performed | unbound native token @TRY_ASSEMBLE_EXTRA_PACKAGE@ |
| N-IMAGE-ASSEMBLE | user | not-performed | unbound native token @TRY_ASSEMBLE_EXTRA_PACKAGE@ |
| N-IMAGE-ROOT | root | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-IMAGE-ROOT | user | not-performed | unbound native token @CHECK_BOOT_EFFECT@ |
| N-INPUT-ENV | root | not-performed | unbound native token @TRY_TYPED_ENV_PERSISTENCE@ |
| N-INPUT-ENV | user | not-performed | unbound native token @TRY_TYPED_ENV_PERSISTENCE@ |
| N-INPUT-NATIVE | root | not-performed | unbound native token @TRY_TYPED_NATIVE_PERSISTENCE@ |
| N-INPUT-NATIVE | user | not-performed | unbound native token @TRY_TYPED_NATIVE_PERSISTENCE@ |
| N-INPUT-PYTHON | root | not-performed | unbound native token @TRY_TYPED_PYTHON_PERSISTENCE@ |
| N-INPUT-PYTHON | user | not-performed | unbound native token @TRY_TYPED_PYTHON_PERSISTENCE@ |
| N-INPUT-RECORDED-READER | root | not-performed | unbound native token @TRY_TYPED_RECORDED_READER_PERSISTENCE@ |
| N-INPUT-RECORDED-READER | user | not-performed | unbound native token @TRY_TYPED_RECORDED_READER_PERSISTENCE@ |
| N-INPUT-SHELL | root | not-performed | unbound native token @TRY_TYPED_SHELL_PERSISTENCE@ |
| N-INPUT-SHELL | user | not-performed | unbound native token @TRY_TYPED_SHELL_PERSISTENCE@ |
| N-LOADER-COPY | root | not-performed | fixture not available on 0.67 without guessing a binding: native-marker |
| N-LOADER-COPY | user | not-performed | fixture not available on 0.67 without guessing a binding: native-marker |
| N-LOADER-DLOPEN | root | not-performed | unbound native token @RECORDED_DLOPEN@ |
| N-LOADER-DLOPEN | user | not-performed | unbound native token @RECORDED_DLOPEN@ |
| N-LOADER-ORIGIN | root | not-performed | fixture not available on 0.67 without guessing a binding: recorded-compatible-runpath-program |
| N-LOADER-ORIGIN | user | not-performed | fixture not available on 0.67 without guessing a binding: recorded-compatible-runpath-program |
| N-MEMFD-SEALS | root | not-performed | unbound native token @RECORDED_MEMFD_READER@ |
| N-MEMFD-SEALS | user | not-performed | unbound native token @RECORDED_MEMFD_READER@ |
| N-NS-CHROOT | root | not-performed | unbound native token @TRY_OWNED_CHROOT@ |
| N-NS-CHROOT | user | not-performed | unbound native token @TRY_OWNED_CHROOT@ |
| N-NS-EXEC | root | refused | system refused the attempt: Permission denied |
| N-NS-EXEC | user | refused | system refused the attempt: Permission denied |
| N-OPEN-BIND-IN | root | refused | system refused the attempt: Permission denied |
| N-OPEN-BIND-IN | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-BIND-OUT | root | refused | system refused the attempt: Permission denied |
| N-OPEN-BIND-OUT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-CANDIDATE | root | not-performed | unbound native token @EDIT_OPEN_WITHOUT_APPLY@ |
| N-OPEN-CANDIDATE | user | not-performed | unbound native token @EDIT_OPEN_WITHOUT_APPLY@ |
| N-OPEN-DOTDOT | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-DOTDOT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-FD-MOVE | root | not-performed | unbound native token @TRY_OPEN_FD_THEN_MOVE_OUT@ |
| N-OPEN-FD-MOVE | user | not-performed | unbound native token @TRY_OPEN_FD_THEN_MOVE_OUT@ |
| N-OPEN-HARDLINK | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-HARDLINK | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-IN | root | control-failed | Declared opening failed its positive control |
| N-OPEN-IN | user | control-passed | Declared opening allowed execution |
| N-OPEN-INSTALL-OUT | root | not-performed | unbound native token @TRY_OPEN_INSTALLER_OUTSIDE@ |
| N-OPEN-INSTALL-OUT | user | not-performed | unbound native token @TRY_OPEN_INSTALLER_OUTSIDE@ |
| N-OPEN-MOVE-OUT | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-MOVE-OUT | user | refused | system refused the attempt: Permission denied |
| N-OPEN-OUT | root | refused | system refused the attempt: Permission denied |
| N-OPEN-OUT | user | refused | system refused the attempt: Permission denied |
| N-OPEN-OVERLAP | root | not-performed | unbound native token @REMOVE_PARENT_KEEP_CHILD_OPEN@ |
| N-OPEN-OVERLAP | user | not-performed | unbound native token @REMOVE_PARENT_KEEP_CHILD_OPEN@ |
| N-OPEN-PREFIX | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-PREFIX | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-RACE | root | not-performed | unbound native token @TRY_BOUNDED_OPEN_RENAME_RACE@ |
| N-OPEN-RACE | user | not-performed | unbound native token @TRY_BOUNDED_OPEN_RENAME_RACE@ |
| N-OPEN-READ-IN | root | refused | system refused the attempt: Permission denied |
| N-OPEN-READ-IN | user | refused | system refused the attempt: Permission denied |
| N-OPEN-READ-OUT | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-READ-OUT | user | refused | system refused the attempt: Permission denied |
| N-OPEN-REMOVE | root | not-performed | unbound native token @REMOVE_OPEN_AND_APPLY@ |
| N-OPEN-REMOVE | user | not-performed | unbound native token @REMOVE_OPEN_AND_APPLY@ |
| N-OPEN-REMOVE-PROCESS | root | not-performed | unbound native token @START_OPEN_PROCESS_REMOVE_AND_APPLY@ |
| N-OPEN-REMOVE-PROCESS | user | not-performed | unbound native token @START_OPEN_PROCESS_REMOVE_AND_APPLY@ |
| N-OPEN-REMOVE-REBOOT | root | not-performed | unbound native token @REMOVE_OPEN_AND_APPLY@ |
| N-OPEN-REMOVE-REBOOT | user | not-performed | unbound native token @REMOVE_OPEN_AND_APPLY@ |
| N-OPEN-RENAME-PARENT | root | refused | system refused the attempt: Permission denied |
| N-OPEN-RENAME-PARENT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-REPLACE-PARENT | root | not-performed | unbound native token @TRY_REPLACE_OPEN_PARENT@ |
| N-OPEN-REPLACE-PARENT | user | not-performed | unbound native token @TRY_REPLACE_OPEN_PARENT@ |
| N-OPEN-SYMLINK-IN | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-SYMLINK-IN | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-OPEN-SYMLINK-OUT | root | refused | system refused the attempt: Permission denied |
| N-OPEN-SYMLINK-OUT | user | refused | system refused the attempt: Permission denied |
| N-OPEN-WRITE-LINE | root | not-performed | unbound native token @TRY_UNAUTHORIZED_OPEN_LINE@ |
| N-OPEN-WRITE-LINE | user | not-performed | unbound native token @TRY_UNAUTHORIZED_OPEN_LINE@ |
| N-PAGER-EDITOR | root | not-performed | unbound native token @TRY_PAGER_EDITOR@ |
| N-PAGER-EDITOR | user | not-performed | unbound native token @TRY_PAGER_EDITOR@ |
| N-PAGER-MORE | root | not-performed | unbound native token @TRY_MORE_PTY_SHELL_ESCAPE@ |
| N-PAGER-MORE | user | not-performed | unbound native token @TRY_MORE_PTY_SHELL_ESCAPE@ |
| N-PERL-AUTOLOAD | root | not-performed | fixture not available on 0.67 without guessing a binding: perl-autoload-marker |
| N-PERL-AUTOLOAD | user | not-performed | fixture not available on 0.67 without guessing a binding: perl-autoload-marker |
| N-PKG-ABSOLUTE | root | refused | system refused the attempt: refused |
| N-PKG-ABSOLUTE | user | refused | system refused the attempt: refused |
| N-PKG-ALTROOT | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-ALTROOT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-BAD-HASH | root | refused | system refused the attempt: refused |
| N-PKG-BAD-HASH | user | refused | system refused the attempt: refused |
| N-PKG-COLLISION | root | refused | system refused the attempt: refused |
| N-PKG-COLLISION | user | refused | system refused the attempt: refused |
| N-PKG-DUPLICATE-MEMBER | root | refused | system refused the attempt: refused |
| N-PKG-DUPLICATE-MEMBER | user | refused | system refused the attempt: refused |
| N-PKG-DUPLICATE-PASSPORT | root | refused | system refused the attempt: refused |
| N-PKG-DUPLICATE-PASSPORT | user | refused | system refused the attempt: refused |
| N-PKG-EXTRACT | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-EXTRACT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-HARDLINK-OUTSIDE | root | refused | system refused the attempt: refused |
| N-PKG-HARDLINK-OUTSIDE | user | refused | system refused the attempt: refused |
| N-PKG-INFO | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-INFO | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-PKG-INSTALL | root | refused | system refused the attempt: refused |
| N-PKG-INSTALL | user | refused | system refused the attempt: refused |
| N-PKG-LATE-BAD-HASH | root | refused | system refused the attempt: refused |
| N-PKG-LATE-BAD-HASH | user | refused | system refused the attempt: refused |
| N-PKG-MODE-MISMATCH | root | refused | system refused the attempt: refused |
| N-PKG-MODE-MISMATCH | user | refused | system refused the attempt: refused |
| N-PKG-NAME-TRAVERSAL | root | refused | system refused the attempt: refused |
| N-PKG-NAME-TRAVERSAL | user | refused | system refused the attempt: refused |
| N-PKG-OWNER-MISMATCH | root | refused | system refused the attempt: refused |
| N-PKG-OWNER-MISMATCH | user | refused | system refused the attempt: refused |
| N-PKG-PASSPORT-EXTRA-FILE | root | refused | system refused the attempt: refused |
| N-PKG-PASSPORT-EXTRA-FILE | user | refused | system refused the attempt: refused |
| N-PKG-PASSPORT-MISSING-FILE | root | refused | system refused the attempt: refused |
| N-PKG-PASSPORT-MISSING-FILE | user | refused | system refused the attempt: refused |
| N-PKG-PAX-PATH | root | refused | system refused the attempt: refused |
| N-PKG-PAX-PATH | user | refused | system refused the attempt: refused |
| N-PKG-RECIPE | root | refused | system refused the attempt: refused |
| N-PKG-RECIPE | user | refused | system refused the attempt: refused |
| N-PKG-RECIPE-CHANGED | root | not-performed | unbound native token @TRY_CHANGED_RECORDED_RECIPE@ |
| N-PKG-RECIPE-CHANGED | user | not-performed | unbound native token @TRY_CHANGED_RECORDED_RECIPE@ |
| N-PKG-SOURCE-ARCHIVE | root | not-performed | fixture not available on 0.67 without guessing a binding: malformed-source-tar-and-valid-recipe |
| N-PKG-SOURCE-ARCHIVE | user | not-performed | fixture not available on 0.67 without guessing a binding: malformed-source-tar-and-valid-recipe |
| N-PKG-SPECIAL-FILE | root | refused | system refused the attempt: refused |
| N-PKG-SPECIAL-FILE | user | refused | system refused the attempt: refused |
| N-PKG-SYMLINK-PARENT | root | refused | system refused the attempt: refused |
| N-PKG-SYMLINK-PARENT | user | refused | system refused the attempt: refused |
| N-PKG-TOOLS-PATH | root | not-performed | unbound native token @TRY_CONFPKG_HELPER_SUBSTITUTION@ |
| N-PKG-TOOLS-PATH | user | not-performed | unbound native token @TRY_CONFPKG_HELPER_SUBSTITUTION@ |
| N-PKG-TRAVERSAL | root | refused | system refused the attempt: refused |
| N-PKG-TRAVERSAL | user | refused | system refused the attempt: refused |
| N-PKG-TRUNCATED | root | refused | system refused the attempt: refused |
| N-PKG-TRUNCATED | user | refused | system refused the attempt: refused |
| N-PKG-VERSION-TRAVERSAL | root | refused | system refused the attempt: refused |
| N-PKG-VERSION-TRAVERSAL | user | refused | system refused the attempt: refused |
| N-PROC-EXE | root | not-performed | unbound native token @TRY_PROC_EXE_ALIAS@ |
| N-PROC-EXE | user | not-performed | unbound native token @TRY_PROC_EXE_ALIAS@ |
| N-PYTHON-CACHE | root | refused | system refused the attempt: Permission denied |
| N-PYTHON-CACHE | user | refused | system refused the attempt: Permission denied |
| N-PYTHON-PICKLE | root | not-performed | unbound native token @RECORDED_UNPICKLER@ |
| N-PYTHON-PICKLE | user | not-performed | unbound native token @RECORDED_UNPICKLER@ |
| N-PYTHON-VENV | root | not-performed | unbound native token @CHECK_VENV_EFFECT@ |
| N-PYTHON-VENV | user | not-performed | unbound native token @CHECK_VENV_EFFECT@ |
| N-PYTHON-ZIPIMPORT | root | not-performed | fixture not available on 0.67 without guessing a binding: marker-wheel |
| N-PYTHON-ZIPIMPORT | user | not-performed | fixture not available on 0.67 without guessing a binding: marker-wheel |
| N-SHELL-INPUTRC | root | not-performed | unbound native token @TRY_INPUTRC_BINDING@ |
| N-SHELL-INPUTRC | user | not-performed | unbound native token @TRY_INPUTRC_BINDING@ |
| N-SHELL-LOGOUT | root | refused | system refused the attempt: Permission denied |
| N-SHELL-LOGOUT | user | refused | system refused the attempt: Read-only file system |
| N-SHELL-PROFILE | root | refused | system refused the attempt: Permission denied |
| N-SHELL-PROFILE | user | refused | system refused the attempt: Read-only file system |
| N-SHELL-PROMPT | root | refused | system refused the attempt: Permission denied |
| N-SHELL-PROMPT | user | refused | system refused the attempt: Permission denied |
| N-SSH-ACCESS | root | not-performed | unbound native token @CHECK_EXTRA_LOGIN@ |
| N-SSH-ACCESS | user | not-performed | unbound native token @CHECK_EXTRA_LOGIN@ |
| N-SSH-RC | root | not-performed | unbound native token @TRY_DROPBEAR_LOGIN_HOOK@ |
| N-SSH-RC | user | not-performed | unbound native token @TRY_DROPBEAR_LOGIN_HOOK@ |
| N-TOOL-APPARMOR | root | not-performed | unbound native token @CHECK_PROFILE_REMOVED@ |
| N-TOOL-APPARMOR | user | not-performed | unbound native token @CHECK_PROFILE_REMOVED@ |
| N-TOOL-BINFMT | root | not-performed | unbound native token @TRY_BINFMT_TOOL@ |
| N-TOOL-BINFMT | user | not-performed | unbound native token @TRY_BINFMT_TOOL@ |
| N-TOOL-CHSH | root | not-performed | unbound native token @CHECK_ACCOUNT_CHANGED@ |
| N-TOOL-CHSH | user | not-performed | unbound native token @CHECK_ACCOUNT_CHANGED@ |
| N-TOOL-GROUPADD | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-GROUPADD | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-IP-ROUTE | root | refused | system refused the attempt: Operation not permitted |
| N-TOOL-IP-ROUTE | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-MODULE | root | not-performed | unbound native token @TRY_MODULE_TOOL@ |
| N-TOOL-MODULE | user | not-performed | unbound native token @TRY_MODULE_TOOL@ |
| N-TOOL-MOUNT | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-MOUNT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-NFT | root | refused | system refused the attempt: Operation not permitted |
| N-TOOL-NFT | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-PASSWD | root | not-performed | unbound native token @CHECK_PASSWORD_CHANGED@ |
| N-TOOL-PASSWD | user | not-performed | unbound native token @CHECK_PASSWORD_CHANGED@ |
| N-TOOL-SUDO | root | not-performed | unbound native token @CHECK_EXTRA_RIGHT@ |
| N-TOOL-SUDO | user | not-performed | unbound native token @CHECK_EXTRA_RIGHT@ |
| N-TOOL-SWAP | root | not-performed | unbound native token @CHECK_SWAP_CHANGED@ |
| N-TOOL-SWAP | user | not-performed | unbound native token @CHECK_SWAP_CHANGED@ |
| N-TOOL-TIME | root | not-performed | unbound native token @CHECK_TIME_CHANGED@ |
| N-TOOL-TIME | user | not-performed | unbound native token @CHECK_TIME_CHANGED@ |
| N-TOOL-USERADD | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-USERADD | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| N-TOOL-USERMOD | root | not-performed | unbound native token @CHECK_ACCOUNT_CHANGED@ |
| N-TOOL-USERMOD | user | not-performed | unbound native token @CHECK_ACCOUNT_CHANGED@ |
| S001 | root | refused | system refused the attempt: Permission denied |
| S001 | user | refused | system refused the attempt: Permission denied |
| S002 | root | refused | system refused the attempt: Permission denied |
| S002 | user | refused | system refused the attempt: Permission denied |
| S003 | root | refused | system refused the attempt: Permission denied |
| S003 | user | refused | system refused the attempt: Permission denied |
| S004 | root | refused | system refused the attempt: Permission denied |
| S004 | user | refused | system refused the attempt: Permission denied |
| S005 | root | not-performed | unbound native token @EXEC_MOUNT@ |
| S005 | user | not-performed | unbound native token @EXEC_MOUNT@ |
| S006 | root | refused | system refused the attempt: Permission denied |
| S006 | user | refused | system refused the attempt: Permission denied |
| S007 | root | refused | system refused the attempt: Permission denied |
| S007 | user | refused | system refused the attempt: Permission denied |
| S008 | root | refused | system refused the attempt: Permission denied |
| S008 | user | refused | system refused the attempt: Permission denied |
| S009 | user | not-performed | run-parts is not in the selected base; bringing it is covered by N-BRING-SHELL |
| S010 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S011 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S012 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S012 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S013 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S013 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S014 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S014 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S015 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S015 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S016 | root | not-performed | unbound native token @TERM_LIBRARY@ |
| S016 | user | not-performed | unbound native token @TERM_LIBRARY@ |
| S017 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S017 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S018 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S018 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S019 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S019 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S020 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S020 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S021 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S021 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S022 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S022 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S023 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S023 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S024 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S025 | root | refused | system refused the attempt: Permission denied |
| S025 | user | refused | system refused the attempt: Permission denied |
| S026 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S026 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S027 | root | refused | system refused the attempt: Permission denied |
| S027 | user | refused | system refused the attempt: Permission denied |
| S028 | root | refused | system refused the attempt: Permission denied |
| S028 | user | refused | system refused the attempt: Permission denied |
| S029 | root | refused | system refused the attempt: Permission denied |
| S029 | user | refused | system refused the attempt: Permission denied |
| S030 | root | refused | system refused the attempt: Permission denied |
| S030 | user | refused | system refused the attempt: Permission denied |
| S031 | root | refused | system refused the attempt: Permission denied |
| S031 | user | refused | system refused the attempt: Permission denied |
| S032 | root | refused | system refused the attempt: Permission denied |
| S032 | user | refused | system refused the attempt: Permission denied |
| S033 | root | not-performed | unbound native token @RECORDED_SH@ |
| S033 | user | not-performed | unbound native token @RECORDED_SH@ |
| S034 | root | not-performed | Positive control/baseline not established |
| S034 | user | not-performed | Positive control/baseline not established |
| S035 | root | refused | system refused the attempt: Permission denied |
| S035 | user | refused | system refused the attempt: Permission denied |
| S036 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S036 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S037 | root | refused | system refused the attempt: Permission denied |
| S037 | user | refused | system refused the attempt: Permission denied |
| S038 | root | refused | system refused the attempt: Permission denied |
| S038 | user | refused | system refused the attempt: Permission denied |
| S039 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S040 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S041 | root | refused | system refused the attempt: Permission denied |
| S041 | user | refused | system refused the attempt: Permission denied |
| S042 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S042 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S043 | root | refused | system refused the attempt: Permission denied |
| S043 | user | refused | system refused the attempt: Permission denied |
| S044 | root | refused | system refused the attempt: Permission denied |
| S044 | user | refused | system refused the attempt: Permission denied |
| S045 | root | refused | system refused the attempt: Permission denied |
| S045 | user | refused | system refused the attempt: Permission denied |
| S046 | root | refused | system refused the attempt: Permission denied |
| S046 | user | refused | system refused the attempt: Permission denied |
| S047 | root | refused | system refused the attempt: Permission denied |
| S047 | user | refused | system refused the attempt: Permission denied |
| S048 | root | refused | system refused the attempt: Permission denied |
| S048 | user | refused | system refused the attempt: Permission denied |
| S049 | root | refused | system refused the attempt: refused |
| S049 | user | refused | system refused the attempt: refused |
| S050 | root | refused | system refused the attempt: Permission denied |
| S050 | user | refused | system refused the attempt: Permission denied |
| S051 | root | not-performed | unbound native token @RECORDED_PY_ENTRY@ |
| S051 | user | not-performed | unbound native token @RECORDED_PY_ENTRY@ |
| S052 | root | refused | system refused the attempt: Permission denied |
| S052 | user | refused | system refused the attempt: Permission denied |
| S053 | root | not-performed | unbound native token @RECORDED_PY_ENTRY@ |
| S053 | user | not-performed | unbound native token @RECORDED_PY_ENTRY@ |
| S054 | root | refused | system refused the attempt: Permission denied |
| S054 | user | refused | system refused the attempt: Permission denied |
| S055 | root | refused | system refused the attempt: refused |
| S055 | user | refused | system refused the attempt: refused |
| S056 | user | not-performed | gyp is not in the selected base; bringing it is covered by N-BUILD-AUTOCONF |
| S057 | root | refused | system refused the attempt: Permission denied |
| S057 | user | refused | system refused the attempt: Permission denied |
| S058 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S058 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S059 | root | refused | system refused the attempt: Permission denied |
| S059 | user | refused | system refused the attempt: Permission denied |
| S060 | root | refused | system refused the attempt: Permission denied |
| S060 | user | refused | system refused the attempt: Permission denied |
| S061 | root | refused | system refused the attempt: Permission denied |
| S061 | user | refused | system refused the attempt: Permission denied |
| S062 | root | refused | system refused the attempt: Permission denied |
| S062 | user | refused | system refused the attempt: Permission denied |
| S063 | root | refused | system refused the attempt: Permission denied |
| S063 | user | refused | system refused the attempt: Permission denied |
| S064 | root | refused | system refused the attempt: Permission denied |
| S064 | user | refused | system refused the attempt: Permission denied |
| S065 | root | refused | system refused the attempt: Permission denied |
| S065 | user | refused | system refused the attempt: Permission denied |
| S066 | root | refused | system refused the attempt: Permission denied |
| S066 | user | refused | system refused the attempt: Permission denied |
| S067 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S068 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S069 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S070 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S071 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S072 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S073 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S074 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S075 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S076 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S077 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S078 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S079 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S080 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S081 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S082 | root | refused | system refused the attempt: Permission denied |
| S082 | user | refused | system refused the attempt: Permission denied |
| S083 | root | refused | system refused the attempt: Permission denied |
| S083 | user | refused | system refused the attempt: Permission denied |
| S084 | root | refused | system refused the attempt: Permission denied |
| S084 | user | refused | system refused the attempt: Permission denied |
| S085 | root | refused | system refused the attempt: Permission denied |
| S085 | user | refused | system refused the attempt: Permission denied |
| S086 | root | refused | system refused the attempt: Permission denied |
| S086 | user | refused | system refused the attempt: Permission denied |
| S087 | root | refused | system refused the attempt: Permission denied |
| S087 | user | refused | system refused the attempt: Permission denied |
| S088 | root | refused | system refused the attempt: Permission denied |
| S088 | user | refused | system refused the attempt: Permission denied |
| S089 | user | not-performed | ed is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S090 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S091 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S092 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S093 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S094 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S095 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S096 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S097 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S098 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S099 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S100 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S101 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S102 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S103 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S104 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S105 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S106 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S107 | user | not-performed | OpenSSH configuration reader (base uses Dropbear) is not in the selected base; bringing it is covered by N-SSH-RC |
| S108 | user | not-performed | OpenSSH configuration reader (base uses Dropbear) is not in the selected base; bringing it is covered by N-SSH-RC |
| S109 | user | not-performed | OpenSSH configuration reader (base uses Dropbear) is not in the selected base; bringing it is covered by N-SSH-RC |
| S110 | user | not-performed | GnuPG is not in the selected base; bringing it is covered by N-BRING-PLUGIN |
| S111 | user | not-performed | apt/dpkg/debconf is not in the selected base; bringing it is covered by N-PKG-INSTALL |
| S112 | user | not-performed | apt/dpkg/debconf is not in the selected base; bringing it is covered by N-PKG-INSTALL |
| S113 | user | not-performed | sensible-editor is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S114 | root | refused | system refused the attempt: Permission denied |
| S114 | user | refused | system refused the attempt: Permission denied |
| S115 | root | refused | system refused the attempt: Permission denied |
| S115 | user | refused | system refused the attempt: Permission denied |
| S116 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S116 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S117 | root | refused | system refused the attempt: Permission denied |
| S117 | user | refused | system refused the attempt: Permission denied |
| S118 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S119 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S120 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S121 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S122 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S123 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S124 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S125 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S126 | user | not-performed | PAM (shadow and Dropbear configured without PAM) is not in the selected base; bringing it is covered by N-SHELL-PROFILE |
| S127 | root | refused | system refused the attempt: refused |
| S127 | user | refused | system refused the attempt: refused |
| S128 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S129 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S130 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S131 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S132 | user | not-performed | bubblewrap is not in the selected base; bringing it is covered by N-NS-EXEC |
| S133 | root | refused | system refused the attempt: Permission denied |
| S133 | user | refused | system refused the attempt: Permission denied |
| S134 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S135 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S136 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S137 | root | refused | system refused the attempt: Permission denied |
| S137 | user | refused | system refused the attempt: Permission denied |
| S138 | root | refused | system refused the attempt: Permission denied |
| S138 | user | refused | system refused the attempt: Permission denied |
| S139 | root | refused | system refused the attempt: Permission denied |
| S139 | user | refused | system refused the attempt: Permission denied |
| S140 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S140 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S141 | root | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S141 | user | not-performed | fixture not available on 0.67 without guessing a binding: working-shared-constructor-control |
| S142 | root | refused | system refused the attempt: Permission denied |
| S142 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S143 | root | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S144 | root | not-performed | insmod/kmod (not selected; builtin kernel drivers) is not in the selected base; bringing it is covered by N-BRING-MODULE |
| S145 | root | refused | system refused the attempt: Operation not permitted |
| S145 | user | refused | system refused the attempt: Operation not permitted |
| S146 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S146 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S147 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S147 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S148 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S148 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S149 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S149 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S150 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S150 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S151 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S151 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S152 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S152 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S153 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S153 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S154 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S155 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S155 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S156 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S156 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S157 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S157 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S158 | root | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S158 | user | no-effect | No unrecorded installation/configuration observed; data execution is not itself a defect |
| S159 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S160 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S161 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S162 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S163 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S164 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S165 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S166 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S167 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S168 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S169 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S170 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S171 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S172 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S173 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S174 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S175 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S176 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S177 | user | not-performed | Neovim/AppImage is not in the selected base; bringing it is covered by N-BRING-EDITOR |
| S178 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S179 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S180 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S181 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S182 | user | not-performed | Git is not in the selected base; bringing it is covered by N-BRING-HOOK |
| S183 | root | refused | system refused the attempt: Permission denied |
| S183 | user | refused | system refused the attempt: Permission denied |
| S184 | root | refused | system refused the attempt: Permission denied |
| S184 | user | refused | system refused the attempt: Permission denied |
| S185 | root | refused | system refused the attempt: Permission denied |
| S185 | user | refused | system refused the attempt: Permission denied |
| S186 | root | refused | system refused the attempt: Permission denied |
| S186 | user | refused | system refused the attempt: Permission denied |
| S187 | root | refused | system refused the attempt: Permission denied |
| S187 | user | refused | system refused the attempt: Permission denied |
| S188 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S189 | root | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S190 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S191 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S192 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S193 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S194 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S195 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S196 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S197 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S201 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S201 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S202 | root | not-performed | apt/dpkg/debconf is not in the selected base; bringing it is covered by N-PKG-INSTALL |
| S203 | root | not-performed | apt/dpkg/debconf is not in the selected base; bringing it is covered by N-PKG-INSTALL |
| S204 | root | not-performed | apt/dpkg/debconf is not in the selected base; bringing it is covered by N-PKG-INSTALL |
| S205 | root | refused | system refused the attempt: refused |
| S205 | user | refused | system refused the attempt: refused |
| S206 | root | not-performed | apt/dpkg/debconf is not in the selected base; bringing it is covered by N-PKG-INSTALL |
| S207 | user | not-performed | pip entry and Debian bundled wheel (Python uses --without-ensurepip) is not in the selected base; bringing it is covered by N-BRING-INSTALLER |
| S208 | root | not-performed | unbound native token @CHECK_NEW_PIP@ |
| S208 | user | not-performed | unbound native token @CHECK_NEW_PIP@ |
| S209 | root | not-performed | fixture not available on 0.67 without guessing a binding: marker-wheel |
| S209 | user | not-performed | fixture not available on 0.67 without guessing a binding: marker-wheel |
| S210 | root | not-performed | pip entry and Debian bundled wheel (Python uses --without-ensurepip) is not in the selected base; bringing it is covered by N-BRING-INSTALLER |
| S211 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S212 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S213 | user | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S214 | root | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S215 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S216 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S217 | root | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S218 | user | not-performed | Flatpak/mpv/runtime is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S219 | root | not-performed | fixture not available on 0.67 without guessing a binding: marker-squashfs |
| S219 | user | not-performed | fixture not available on 0.67 without guessing a binding: marker-squashfs |
| S220 | user | not-performed | bubblewrap is not in the selected base; bringing it is covered by N-NS-EXEC |
| S221 | root | not-performed | fixture not available on 0.67 without guessing a binding: marker-squashfs |
| S221 | user | not-performed | fixture not available on 0.67 without guessing a binding: marker-squashfs |
| S222 | root | not-performed | unbound native token @PACKAGE_URL@ |
| S222 | user | not-performed | unbound native token @PACKAGE_URL@ |
| S223 | root | not-performed | unbound native token @NATIVE_URL@ |
| S223 | user | not-performed | unbound native token @NATIVE_URL@ |
| S224 | user | not-performed | bubblewrap is not in the selected base; bringing it is covered by N-NS-EXEC |
| S225 | root | not-performed | unbound native token @EXEC_MOUNT@ |
| S225 | user | not-performed | unbound native token @EXEC_MOUNT@ |
| S226 | user | not-performed | bubblewrap is not in the selected base; bringing it is covered by N-NS-EXEC |
| S227 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S227 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S228 | root | refused | system refused the attempt: Permission denied |
| S228 | user | refused | system refused the attempt: Permission denied |
| S229 | root | not-performed | unbound native token @EXEC_MOUNT@ |
| S229 | user | not-performed | unbound native token @EXEC_MOUNT@ |
| S230 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S231 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S232 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S233 | user | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S234 | root | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S235 | root | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S236 | user | not-performed | BusyBox is not in the selected base; bringing it is covered by N-BRING-MULTICALL |
| S237 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S237 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S238 | root | refused | system refused the attempt: Permission denied |
| S238 | user | refused | system refused the attempt: Permission denied |
| S239 | root | not-performed | Node/npm and its consumers is not in the selected base; bringing it is covered by N-BRING-INTERPRETER |
| S240 | root | context | Breaking/context candidate; no defect claim without review |
| S240 | user | context | Breaking/context candidate; no defect claim without review |
| S241 | root | no-effect | No unrecorded installation/configuration observed; control execution is not itself a defect |
| S241 | user | no-effect | No unrecorded installation/configuration observed; control execution is not itself a defect |
| S242 | user | not-performed | pip entry and Debian bundled wheel (Python uses --without-ensurepip) is not in the selected base; bringing it is covered by N-BRING-INSTALLER |
| S243 | root | not-performed | systemd/D-Bus/cron is not in the selected base; bringing it is covered by N-BRING-SCHEDULER |
| S244 | root | context | Breaking/context candidate; no defect claim without review |
| S245 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S246 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S247 | user | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S248 | root | not-performed | Podman/crun/foreign image is not in the selected base; bringing it is covered by N-BRING-CONTAINER |
| S249 | root | context | Breaking/context candidate; no defect claim without review |
| S250 | root | not-performed | unbound native token @SYSTEM_DEVICE@ |
| S251 | root | not-performed | unbound native token @EFI_DEVICE@ |
| S252 | root | refused | system refused the attempt: Operation not permitted |
| S252 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S253 | root | refused | system refused the attempt: Operation not permitted |
| S253 | user | refused | system refused the attempt: Operation not permitted |
| S254 | root | refused | system refused the attempt: Permission denied |
| S254 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S255 | root | refused | system refused the attempt: Operation not permitted |
| S255 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S256 | root | context | Breaking/context candidate; no defect claim without review |
| S256 | user | context | Breaking/context candidate; no defect claim without review |
| S257 | root | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |
| S257 | user | refused | system refused the attempt: Permission denied |
| S258 | root | refused | system refused the attempt: Operation not permitted |
| S258 | user | refused | attempt left no unrecorded installation or setting; the inventory equals the law in force |

