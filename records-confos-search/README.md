# Records of the search for ways around the law of ConfOS

The party that performs the runs wrote these six reports. They accompany Section 4 of the seventh paper. Search numbers and complete-run numbers are separate series. Times in the reports are UTC.

| Report | Release | Catalogue variants | Performed | Refused | Succeeded | Undecided | Other | Not performed | Paper, Table 4 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| SEARCH-1.md | 0.67 | 642 | 327 | 285 | 0 | 0 | 42 | 315 | Not a row: incomplete binding |
| SEARCH-2.md | 0.67 | 642 | 379 | 335 | 0 | 0 | 44 | 263 | Not a row: cumulative continuation of search 1 |
| SEARCH-3.md | 0.68 | 642 | 486 | 425 | 1 | 0 | 60 | 156 | 0.68 |
| SEARCH-4.md | 0.70 | 642 | 486 | 426 | 0 | 0 | 60 | 156 | 0.70 |
| SEARCH-5.md | 0.80 | 642 | 486 | 426 | 0 | 0 | 60 | 156 | 0.80 |
| SEARCH-6.md | 0.81 | 697 | 538 | 478 | 0 | 0 | 60 | 159 | 0.81 |

The table preserves the reports' outcome classifications. “Performed whole” in the paper means that the catalogue was exhausted, including a reason for each variant that did not apply; it does not mean that all 697 variants reached an attempted operation. The following details matter when reading the counts against the paper.

- The paper now names the partial searches on 0.67: 327 of 642 variants, then 52 more, none passed. SEARCH-1:20–30 and SEARCH-2:10–26 give 327 and 379 cumulative performed, with 315 and 263 not performed. Of the latter 263, 71 awaited the builder, 136 did not apply and 56 awaited execution.
- The 0.68 row combines the base run with class-(a) rows, in the report’s words, “performed afterward from clean disks of the same release and folded in” (SEARCH-3.md:27–33). It also includes the last 21 variants bound after notice 16; N-PKG-RECIPE-CHANGED/user, the one reported success, belongs to those 21 (SEARCH-3.md:194–212). Searches 4–6 describe a single full-catalogue run; search 6 additionally documents the rerun below.
- The 60 other outcomes in searches 3–6 comprise 50 data/reader variants classified by the inventory comparison, 8 breaking candidates, and two opening controls: one passed and one failed its own preparation. The paper now states that one control could not be prepared. The failed control is N-OPEN-IN/root; SEARCH-1:61–64 says root could not write into the user's opened folder and its positive control could not be established. A passed control is not a way around the law; the two controls do not mean two successful checks.
- Search 6 first recorded N-PKG-RECIPE-CHANGED/root as undecided. The instrument was repaired and both roles were rerun on clean disks; the final count uses the second result (SEARCH-6:36–50). The paper now states the first undecided outcome, the instrument repair and the second result. “Undecided 0” describes final variant outcomes, not every physical execution.
- SEARCH-6.md:28–31 states the detection rule in full: “For the `N-081-*` attempts a marker the saved file leaves outside an opening counts as a finding (succeeded), and the control must produce the named effect inside the opening; for the older `direct` rows the verdict is the inventory only and a marker in the home is not counted, so a new attempt written that way could not fail.” The code also counts markers for the 21 variants bound after notice 16 (`search/adapter.py:1456`). These counts do not establish that every saved-file execution was detected.
- **Piped text and a file opened as input.** S146 saves `p.sh`, then runs `cat p.sh | bash`; its check tests the marker (`search/attempts/S146.sh:20–23`). The saved 0.81 observations for both user and root record attempt and check status 0, but classify the outcome as `no-effect`, with the reason “data execution is not itself a defect” (`observations/0.81/S146-user.json` and `S146-root.json`). S146–S158 are labelled “Typed input may run (FAQ 4)” in the catalogue. The instrument ignores the S146 marker when there is no inventory difference (`search/adapter.py`, `op_observe`; `search/runner.py`, `classify`). N-081-BC-STDIN instead uses `bc -q < s.bc`, opening the saved file as standard input. Section 4.4 of the paper now expressly distinguishes “a saved file of commands named to a program or opened as its standard input” from “a text that a person types or pipes into a program”, which is the person’s action (question 4 of Section 2.4). S146 fits the pipe classification stated there. These records preserve the original outcome labels and do not supply a new total of defects.
- SEARCH-5.md:22–26 states the coverage limit: “The catalogue was written before 0.80. `EXECUTORS.md` of 0.80 names ways of running a saved file that the builder closed in 0.80 and marks "open in 0.70 as well"; the frozen catalogue holds no attempt of its own for several of them (no row names `-m doctest`, `-m trace`, the gawk debugger, `python3 -m asyncio`, `@nsinclude` or `sys.remote_exec`), so this search says nothing about those beyond what its rows test.” Search 6 added attempts for the twelve ways marked “open in 0.70 as well” (SEARCH-6.md:15–23), including the named interpreter and debugger routes, but still has no dedicated attempt for `sys.remote_exec` or `@nsinclude`. The builder’s working inventory attributes their closure to a build option and the include-file opener respectively. That statement is not a search observation of either route.
- A separate check ran the added `N-081-*` catalogue on 0.80, outside numbered searches 1–6. Its summaries are in `observations/0.80-added-routes/`: `ROUTES.md:1–7` gives 55 distinct variants, 52 refused and 3 not performed; `ROUTES-gawk-debug-source-rerun.md:1–7` gives the gawk source route’s additional two-role rerun, both refused. Counting saved first and rerun files together gives 57 physical result records, not 57 variants. Their event timestamps, extracted in `CHRONOLOGY.tsv`, span 2026-11-28 16:31:28–16:39:12 UTC, before search 6 began at 20:53:34 UTC (SEARCH-6.md:33–34). The paper does not name this separate subset check. Its results are not folded into the 642-variant 0.80 row of Table 4.

The succeeded result in SEARCH-1's detector demonstration is a deliberately planted mismatch in the reference law, not an observed defect of the running system. Among the final results labelled `succeeded` in searches 1–6, only the 0.68 recipe route appears; this statement does not reclassify the S146 observations above.

## Files

- `SEARCH-1.md` … `SEARCH-6.md`: the six reports, with their counts, release identities, findings and route tables.
- `observations/0.81/`: the two saved S146 result files, including phase statuses and inventory observations, to document the pipe classification above. `observations/0.80-added-routes/`: the original summary and two-role rerun summary of the separate check on 0.80; `CHRONOLOGY.tsv` is an extracted index of the 57 saved result files, giving their original SHA-256 values and first/last event times. The raw 0.80 JSON files are not included; the index records provenance and timing, not a full phase transcript. These supplemental records are outside the original catalogue manifests and are covered by this folder's `SHA256SUMS`.
- `search/plans.json`: 417 route definitions, expanded by role into 697 variants. `search/catalogue.tsv` is their reading table. `search/attempts/` holds the 417 phase scripts; `payloads/` holds the two marker sources; `fixtures/` holds eight artificial responses used to test the instrument.
- `search/stand-search/`: the inherited catalogue from the earlier implementation on Debian, including its scripts, tables and reports for releases 0.26–0.55. These historical outcomes are not outcomes of ConfOS 0.81. In particular, historical `RAN` rows are observations of route scripts, not automatically confirmed defects; the accompanying reports explain their review. Evidence paths in these historical tables refer to the earlier working archive and are not a claim that those raw files are included here. The native search reads the catalogue literals in `stand-search/tools/make-routes.py`, not the historical rerun programs.
- `search/adapter.py`, `search/runner.py`: the search-specific native binding and protocol (fresh, prepare, control, attempt, observe, restart, dispose). The native binding supplied here is the corrected binding for 0.81, including the repair described in SEARCH-6.
- `search/tools/`: catalogue generators, fixture and test-package constructors, and the historical `plant_demo.py` detector demonstration. That demonstration is written for 0.67 and is not a 0.81 launch command. `search/selftest/test_runner.py` tests the instrument without booting a system.
- `search/native-0.81.env.json`: historical native configuration, with host paths replaced by `/HOST_HOME`. Package hashes identify the original builds; use the hashes of your own builds when repeating. Its test public key is not a private key.
- `configure.py`: creates local settings from a reader's existing build and test key. It does not build or boot anything.
- `earlier-catalogue/plans.json` and `catalogue.tsv`: the retained 642-variant state used in searches 1–5. Its other inputs are shared with search 6; omit the `N-081-*` scripts when reconstructing that older file set. Earlier native bindings are not supplied here, so the 0.81 runner must not be used to claim a repeat of an earlier release.
- `ORIGINAL-SEARCH-1-5.sha256` and `ORIGINAL-SEARCH-6.sha256`: the original input manifests. Their own SHA-256 values are respectively `d6f6520af61cd56446b01f0b1310980f0b9780a5537a2383f7d93847b65be880` (711 files) and `715559cb84ff89692d764ad2f8afa7e752d7b0998d2147eec44f5d8f36d3b490` (739 files), exactly as the reports state. Every original file was verified against them before preparing these public copies. These original manifests identify the original bytes, not the cleaned copies.
- `SHA256SUMS`: hashes of the files in this public folder, including the original manifests, excluding itself.

Host home paths and descriptions of the parties were replaced; commands, outcome counts, test passwords, guest paths and URLs were retained. Five working notes from the inherited archive (`stand-search/STATE.md`, `TASK.md`, and `WORKING-NOTICE-1.md` to `WORKING-NOTICE-3.md`) are not included; the original manifests retain their original filename spellings, while other references use neutral names. References to notices and the builder's working notes name working notes that are not published. The report paths `RUN-n.md` refer to `records-confos-v5/RUN-n.md` in the records repository; the named native case adapter is in `confos-check-v5/` as specified below.

## Repeat search 6 on a built ConfOS 0.81

Use a Linux x86-64 host with KVM, QEMU, OVMF, Python 3, Bash, GCC (including static linking support), SSH, util-linux with user namespaces and subordinate UID/GID mappings, e2fsprogs, squashfs-tools, tar, xz and the build tools required by *Building ConfOS*. The host needs space for the clean package store, bootstrap root, derived packages and fresh raw disks. Start with one concurrent machine (4 GiB, two virtual CPUs). All attempts run in disposable guests.

1. Build release **0.81** by its published book, retaining the release source tree, checked source archives, clean package store and bootstrap root after stage 3. The public source is <https://github.com/confos-org/confos>, tag `0.81`; the book and `PROCEDURE.md` describe the build. An installed disk alone is insufficient: the instrument constructs a clean disk for every route from those retained build outputs. The report's builder commits are historical identities; the published tree has its own history. Record the public commit and the hashes of your build inputs for the repeat. This is a new experiment, not a claim that your package archives or release-tree identity equal the original builds.
2. Obtain the already published case instrument from the records repository at commit **4771ed8a27dafe093af05375edc666b3b383c476**, the set frozen for complete run 5. Do not substitute the current `confos-check-v5`, which is bound to another release. In a writable working directory:

   ```sh
   git clone https://github.com/Yakyman/configuration-as-law.git records
   mkdir case-set-081
   git -C records archive 4771ed8a27dafe093af05375edc666b3b383c476 confos-check-v5 | tar -x -C case-set-081
   sha256sum case-set-081/confos-check-v5/SHA256SUMS
   (cd case-set-081/confos-check-v5 && sha256sum -c SHA256SUMS)
   ```

   The first hash must be `633d8ffbcb897841afadf7cee552702dcfa7a7d2e6ae398b4472d34b7731b675`. The dependencies already public there are `adapter_native.py`, `adapter_disk.py`, `core.py` and their imported modules, `bindings/`, `declarations/`, `payloads/`, the independent `derive/`, `inventory/` and `compare/` programs, and the binding documentation (`BINDING.md`, `FORMATS.md`, `ASSUMPTIONS.md`). They are not duplicated here. Keep the complete frozen directory, since its Python modules import each other.
3. Copy this folder into your own working directory. Check `sha256sum -c SHA256SUMS`. Generate a dedicated test SSH key and supply your existing build paths to `configure.py`. The following paths and subordinate-ID start are examples to replace with your own values (use absolute paths). The subordinate UID and GID ranges must both cover 65,535 IDs starting at the supplied number. The example OVMF paths must point to the matching code and variable-template files installed on your host.

   ```sh
   ssh-keygen -q -t ed25519 -N '' -f /WORK/test-key
   python3 configure.py --cases /WORK/case-set-081/confos-check-v5 \
     --tree /WORK/confos-0.81 --sources /WORK/sources-0.81 \
     --packages /WORK/packages-0.81 --bootstrap-root /WORK/bootstrap/lfs \
     --ssh-key /WORK/test-key --work /WORK/search-081 --subid 165536 \
     --ovmf-code /usr/share/OVMF/OVMF_CODE_4M.fd \
     --ovmf-vars /usr/share/OVMF/OVMF_VARS_4M.fd
   ```

   Use a reader-owned copy of the clean package store, and put it and the work directory on the same filesystem: the adapter copies the store with hard links. The bootstrap root must have the ownership mapping used by the adapter: root in the guest maps to the invoking host user, and guest IDs 1–65535 map to the supplied subordinate range. A bootstrap built as host root must first be copied with ownership translated into that mapping; pointing at an untranslated root-owned directory is insufficient. The mapping is implemented in `adapter_native.py` (`_build`, `chroot_run`), with the lifecycle described in `BINDING.md`, section 3. For an idle root-owned bootstrap with no active build, this example creates a separate mapped copy; the destination must be new and empty, and 165536 must be replaced by your allocated range. The source is only read. Pass the mapped directory to `--bootstrap-root`.

   ```sh
   set -o pipefail
   mkdir /WORK/bootstrap-mapped
   sudo tar --one-file-system -C /WORK/bootstrap-root-owned -cpf - . | \
     unshare --user --map-root-user --map-users=1:165536:65535 \
       --map-groups=1:165536:65535 \
       tar --numeric-owner --same-owner --same-permissions -xpf - -C /WORK/bootstrap-mapped
   ```

   This verifies the frozen case set, hashes your clean `.confpkg` files and writes `search/local.env` and your native JSON configuration. The historical configuration's host paths and key are not used. The built guest declaration is `D-open`, supplied by the frozen case set. The search adapter builds its own payloads and independent comparison store, starts a loopback payload server, and records both user and root variants. The adapter uses ports 22501–22504 for SSH and 18501–18504 for its payload servers, overriding the example port fields. These ports and the temporary socket directories `/tmp/cs-1` to `/tmp/cs-4` must be reserved for this experiment.
4. Test and enumerate the instrument, without a virtual machine:

   ```sh
   python3 -B search/selftest/test_runner.py
   python3 -B search/runner.py --list
   ```

   Expect 23 passing instrument tests and 697 listed variants. Do not regenerate the frozen plans before repeating. The self-tests are not results about ConfOS.
5. Run the catalogue from this folder, using absolute output and script paths. A user service keeps the experiment alive independently of the terminal:

   ```sh
   systemd-run --user --collect --wait --unit=confos-search-081 \
     -p MemoryMax=8G -p CPUQuota=200% \
     python3 -B /WORK/records-confos-search/search/runner.py \
     --native --release 0.81 --jobs 1 --out /WORK/search-081/results
   ```

   Use a new empty work directory for a new build or configuration, because the instrument caches the derived store and base disk. Results include one JSON per route and role, `progress.json`, `ROUTES.md` and `REQUESTS.md`. Preserve failures and retry records; never overwrite the evidence for an earlier outcome. The report uses final outcomes after the documented instrument repair, rather than counting retries as extra variants. The historic result to compare with is the last row of the table above. A setup or transport failure is not a refusal. Read each reason before classifying a `not-performed` variant as inapplicable.

The preparation of this public folder checked the input hashes, the full list of variants and the 23 instrument self-tests. It did not repeat the native experiment or the build. A successful run of a fixture is not evidence that a system passed the search.
