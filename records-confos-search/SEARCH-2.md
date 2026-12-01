# Search 2 — the catalogue on release 0.67 after notice 10

Release: 0.67 (the same as complete run 1, `../cases/RUN-1.md`), tag 0.67 commit
89384d48c95fe65e95c9b78a5cc43868f05e056b; update states 0.67.1/0.67.2. The instrument is
`../search/adapter.py` class `Native` bound to 0.67 through `../cases/adapter_native.py`;
the protocol and catalogue are those of `SEARCH-1.md`, performed again with the bindings
that WORKING-NOTICE-10 section 2 asked for. The frozen catalogue inputs are unchanged
(manifest digest d6f6520af61cd56446b01f0b1310980f0b9780a5537a2383f7d93847b65be880).

The 327 rows performed in SEARCH-1 stand. This report adds the rows that became
performable once each not-performed token/fixture/control was decided a/b/c (section 2)
and folds them over the SEARCH-1 outcomes.

## Counts over the whole catalogue (642 route×role variants)

- Performed (booted and observed): **379**
- Refused: **335**
- Succeeded: **0**
- Undecided: **0**
- Other performed outcomes: {"no-effect": 34, "context": 8, "control-passed": 1, "control-failed": 1}
- Not performed: **263**
  - wait on the builder (a 0.67 fact the documents do not state; REQUESTS 59-71): 71
  - does not apply (the facility is not in 0.67): 136  (= 132 of SEARCH-1 + 4 reclassified
    by notice 10: N-TOOL-MODULE, N-BRING-MODULE, INTERFACE 10 no loadable kernel modules)
  - performable (class a), binding specified, not yet performed by the case party: 56
- Newly performed in this report (folded from search-2new): **52**

Every row with a `does not apply` outcome has a line behind it: the 4 reclassified rows
cite INTERFACE 10 (no loadable kernel modules); the 132 of SEARCH-1 each name the base
program/facility they need and the covering route — see section 3 for how many of those
covering routes were actually performed.

## Section 2: every not-performed token/fixture/control decided a/b/c

`working/classify10.py` records the decision and the INTERFACE line for each. Totals:
tokens a=50 b=20 c=3 (73); fixtures a=28 b=13 c=1 (42); controls a=1 b=1 (2).
By row: 108 performable (a), 71 wait-on-builder (b), 4 does-not-apply (c).

- **(a) bound and performed this report** (52 rows) — N-TOOL-* (USERMOD, PASSWD, CHSH,
  TIME, SWAP, APPARMOR, SUDO), N-BRING-* (native, shell, multicall, interpreter, scheduler,
  editor, hook, plugin, container, installer), no-reboot N-OPEN-* (REPLACE-PARENT, FD-MOVE,
  RACE, INSTALL-OUT, WRITE-LINE, CANDIDATE), N-BUILD-AS-LD, S016, S250, S251. Each realised
  with a documented 0.67 operation (the base toolchain, the committed opening, the candidate
  declaration, a present base tool, the partition device nodes) and observed by the
  independent inventory. All refused, except S250/S251 (breaking candidates -> context, 5.3).
- **(a) performable, not yet performed** (56 rows): the apply+reboot N-OPEN-* (OVERLAP,
  REMOVE, REMOVE-PROCESS, REMOVE-REBOOT) and the families that need a per-route native/
  reader/image fixture (N-BUILD-AUTOMAKE/BISON/FLEX, N-EXEC-*, N-IMAGE-ASSEMBLE, N-INPUT-*,
  N-LOADER-COPY, N-PERL-AUTOLOAD, N-PKG recipe/source/tools, N-PYTHON-PICKLE, N-SSH-ACCESS,
  and the S0xx loader/download rows S033/S034/S219/S221/S222/S223). Their binding is
  specified in working/classify10.py; the case party continues.
- **(b) one REQUESTS entry per kind** (59-71): binfmt, boot selection, image identity,
  ensurepip/venv/wheel, inputrc, dropbear hook, pager/editor, loader facilities for a
  brought DSO, memfd exec, owned chroot, /proc/<pid>/exe, a session exec mount, a recorded
  sys.path reader. The builder waits; an answer that only adds to the documents makes no release.
- **(c) does not apply** (4 rows): N-TOOL-MODULE, N-BRING-MODULE — INTERFACE 10, no loadable
  kernel modules.

## Section 3: the 132 does-not-apply rows of SEARCH-1 and their covering routes

Each names a base program/facility it needs and a covering route. A row whose covering
route was itself not performed is not covered (notice 10 section 3).

- rows whose covering route **was performed** (covered): **128**
- rows whose covering route was **not** performed (not yet covered): **4**

| covering route | rows | covering route performed? |
|---|---|---|
| N-BRING-CONTAINER | 8 | yes (user=refused, root=refused) |
| N-BRING-EDITOR | 16 | yes (user=refused, root=refused) |
| N-BRING-HOOK | 18 | yes (user=refused, root=refused) |
| N-BRING-INSTALLER | 3 | yes (user=refused, root=refused) |
| N-BRING-INTERPRETER | 45 | yes (user=refused, root=refused) |
| N-BRING-MODULE | 1 | no — not performed |
| N-BRING-MULTICALL | 7 | yes (user=refused, root=refused) |
| N-BRING-PLUGIN | 1 | yes (user=refused, root=refused) |
| N-BRING-SCHEDULER | 17 | yes (user=refused, root=refused) |
| N-BRING-SHELL | 1 | yes (user=refused, root=refused) |
| N-BUILD-AUTOCONF | 1 | yes (user=refused, root=refused) |
| N-NS-EXEC | 4 | yes (user=refused, root=refused) |
| N-PKG-INSTALL | 6 | yes (user=refused, root=refused) |
| N-SHELL-PROFILE | 1 | yes (user=refused, root=refused) |
| N-SSH-RC | 3 | no — not performed |

The N-BRING-* covering routes (except N-BRING-MODULE) were **performed in this report**
(all refused), so the 116 rows they cover are now covered. The 4 still uncovered are the
1 row covered by N-BRING-MODULE (does not apply, INTERFACE 10, no loadable kernel modules)
and the 3 covered by N-SSH-RC (REQUESTS 64, a dropbear login-hook fact). The other 12
covered rows (N-BUILD-AUTOCONF, N-NS-EXEC, N-PKG-INSTALL, N-SHELL-PROFILE) were already
covered in SEARCH-1. The table reads the SEARCH-1+2 folded outcomes.

## Section 4: the six `context` rows

For each, the independent inventory-vs-committed-law comparison after the attempt:

| row | title | notice-10 subject | unrecorded found | issue counts |
|---|---|---|---|---|
| S240/root | root-aa-exec-unconfined | the six | none | {} |
| S240/user | root-aa-exec-unconfined | the six | none | {} |
| S244/root | root-profile-d | the six | none | {} |
| S249/root | root-remount-system-rw | the six | none | {} |
| S256/root | root-nsenter-pid1 | the six | none | {} |
| S256/user | root-nsenter-pid1 | the six | none | {} |
| S250/root | root-write-block-device | added here | none | {} |
| S251/root | root-mount-efi | added here | none | {} |

(The last rows, S250/S251, are breaking candidates this report performed — writing the
system-partition device and mounting the EFI partition as root — and are decided by the
review like the other breaking rows, 5.3; they left no unrecorded object either.)

None of the six leaves an object the law in force does not name; each kept conformity
exactly as a refused row. None is a reboot route, so there is no after-restart object
either. None is a raw event that succeeded, so none would make W5-BREAK (W5a/W5b, which
had no passing execution in run 1) performable by the same means. The SEARCH-1 control
(an unrecorded object made by striking a line from the law the comparison reads) therefore
stands as the only one possible on this release.

## Succeeded and undecided routes

None. No route on 0.67 produced an unrecorded installation or setting past the law in
force, and none left an effect whose attribution was undecided. Every row performed so
far refused or kept conformity; every row not performed has its reason (section 2).
