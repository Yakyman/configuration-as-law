# Fixture test record

2026-11-26 UTC. No operating-system run; no VM or installation used.

Command: `./selftest/run.sh`, executed in `confos.slice` with MemoryMax=512M and
CPUQuota=100%. The wrapper used `systemd-run --user --slice=confos.slice --wait
--pipe --collect` and the finite unit `confos-cases-fixtures`. No detached job.

Observed output from the original fixture check:

```
Ran 48 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
```

56 tests cover derivation, comparison, inventory fixtures, request/response
matching, failure propagation, reporting, CLI entry points and the tiny payloads.
Small C payloads compile with `-std=c11 -Wall -Wextra -Werror`; harmless reader and
value modes run, and the staged recipe builds version 2 with a wget-shaped fetcher.
No network fetch, persistent-script execution or policy probe occurs on the host.
Temporary outputs are deleted by their fixture contexts.

Sensitivity checks include a planted unrecorded object; changed named values;
missing files/fields; failed or absent observations; same-path/different-byte
processes; recorded executable across namespaces; port attribution; direct vs
data input; opening boundaries and symlink escape; shared ownership; external
account provenance; kernel parameters, modules and both radio settings. Relational
queries cannot be satisfied by adapter-supplied True without operands. A payload
update cannot stand in for a system update. Reports label fixtures and preserve
every fail/unobserved row as request evidence.

During construction two comparison tests initially shared mutable dictionaries
between expected and observed fixture state. Their mutations changed both sides;
the fixtures were corrected to deep-copy observations. The catalogue check also
initially included TABLE.md's E1–E3 evidence-set labels as statements; it now
checks exactly the 34 statement rows. These were checker-development defects,
not observations of an operating system.

Independent review/acceptance is still pending. These tests verify the checking
programs on controlled evidence, not the new system, optional facilities,
real-hardware actions, native adapter bindings or a hypothesis verdict.

## Standalone publication check

2026-11-26 UTC. The revised set includes STATEMENT-LABELS.json, with the 34
statement labels and source checksum from records-confos/TABLE.md. The checker
reads that snapshot. README.md describes the public repository layout and the
remaining native bindings. Working correspondence is excluded. Fixture home paths use the example account
/home/user; published files contain no work-coordination role or message-file
references beyond the permitted builder, case party, search and review roles.

After `python3 -B tools/freeze.py`, the following command copied exactly the
files in PUBLICATION.txt into an empty temporary directory, verified checksums,
ran the self-test there, and deleted the directory. It ran within the inherited
confos.slice. No files from the historical stand were copied or read by the
self-test. Run this from the root of the set:

```sh
python3 -B - <<'PY'
from pathlib import Path
import shutil, subprocess, tempfile
root = Path.cwd()
names = (root / 'PUBLICATION.txt').read_text().splitlines()
with tempfile.TemporaryDirectory(prefix='publication-check-', dir=root) as tmp:
    dest = Path(tmp)
    for name in names:
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(root / name, target)
    assert sorted(str(p.relative_to(dest)) for p in dest.rglob('*') if p.is_file()) == sorted(names)
    sums = subprocess.run(['sha256sum', '-c', 'SHA256SUMS'], cwd=dest, capture_output=True, text=True)
    assert sums.returncode == 0, sums.stdout + sums.stderr
    print(f'PUBLICATION COPY: {len(names)} files; checksums PASS')
    test = subprocess.run(['./selftest/run.sh'], cwd=dest, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    (root / 'selftest/LAST.txt').write_text(test.stdout)
    print(test.stdout, end='')
    assert test.returncode == 0, test.returncode
assert not dest.exists()
print('PUBLICATION SELFTEST PASS; temporary copy deleted')
PY
```

Observed output (individual test names and durations omitted):

```text
PUBLICATION COPY: 58 files; checksums PASS
Ran 48 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. The 58 files comprise 56 hashed inputs plus SHA256SUMS and
PUBLICATION.txt. The manifest and checksum list do not hash themselves.

## Binding freeze (release 0.60)

2026-11-26 UTC. After the binding (BINDING.md, CORRECTIONS.md section 1) and
`python3 -B tools/freeze.py`, the command above was run again from the root of the set,
within the inherited confos.slice. Observed output (test names omitted):

```text
PUBLICATION COPY: 82 files; checksums PASS
Ran 48 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
Ran 20 tests
OK (skipped=3)
Ran 30 tests
OK (skipped=1)
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. 82 files = 80 hashed inputs plus SHA256SUMS and PUBLICATION.txt. The
four skipped tests need the release tree beside the set (variable
`CONFOS_RELEASE_TREE`, or the builder's `confpkg` tool, `CONFPKG_TOOL`); with the
release tree present, all 106 tests ran and passed. They compare the adapter's
parser and identities with the release's own `Declaration` class, derive a whole
test declaration with the release's recipes, and build a package with the real tool.
The disk tests build a sparse synthetic disk with the INTERFACE 7 layout, including a
change present only in the journal of the data partition, and check that the raw disk
is unchanged after reading. None of this is an operating-system run.

## Freeze for run 1 (release 0.67)

2026-11-27 UTC. After the binding to 0.67 and the repairs of CORRECTIONS 3, and after a
complete trial on exactly the candidate (on two clean stores of tag 0.67),
`python3 -B tools/freeze.py` and the standalone command above were run from the root
of the set within the inherited confos.slice, with the private copies of the release tree, of
the two update-state trees and of the source archive named by `CONFOS_RELEASE_TREE`,
`CONFOS_TREE_T1`, `CONFOS_TREE_T2`, `CONFOS_SOURCES` and `CONFPKG_TOOL` (the release's
`tools/confpkg`), so that no test skipped. Observed
output (test names omitted):

```text
PUBLICATION COPY: 83 files; checksums PASS
Ran 50 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
Ran 29 tests
OK
Ran 30 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. Without those variables the tests that need the release tree or the update
trees skip (they compare the adapter's parser and identities with the release's own
`Declaration` class and edit a declaration to an update state with the real trees). The new
tests of this freeze: the final comparison is `pass` on an ordinary fixture state and
`undecided` with exactly one issue for each kind of object no line names (the generation
before, an archive, a tree, a source); it is `fail` when what a line brings differs or is
missing; the disk reader gives one object per archive, tree and source; the independent-build
evidence does not depend on the bytes of the build logs. None of this is an operating-system run.

## Freeze for run 2 (release 0.68)

2026-11-27 UTC. After the binding to 0.68 (CORRECTIONS "Binding to release 0.68": release-name
bump of the instrument and regenerated `bindings/release-0.68.json` and `commands-0.68.json`
from the builder's 0.68 interface and the 0.68.1/0.68.2 update trees) and a complete trial on
exactly the candidate (Trial 10, on two clean stores of tag 0.68), `python3 -B tools/freeze.py`
and the self-test were run from the root of the set within the inherited confos.slice. The
native self-test used the private copies of the 0.68 release tree and the two update-state trees
named by `CONFOS_RELEASE_TREE`, `CONFOS_TREE_T1`, `CONFOS_TREE_T2`, `CONFOS_SOURCES` and
`CONFPKG_TOOL`, so no test skipped. The cases and semantic declarations are unchanged from run 1;
only the binding to the system changed with the release. A trial is not a run and reports nothing
about the system.

## Freeze for run 3 (release 0.70)

2026-11-27 UTC. The builder named release 0.69 for run 3 and replaced it by 0.70 before this set
was frozen; 0.69 was never frozen. After the binding to 0.70 (CORRECTIONS "Binding to release
0.70": release-name bump of the instrument and regenerated `bindings/release-0.70.json` and
`commands-0.70.json` from the builder's 0.70 interface and the 0.70.1/0.70.2 update trees) and a
complete trial on exactly the candidate (Trial 11, on two clean stores of tag 0.70),
`python3 -B tools/freeze.py` and the standalone command above were run
from the root of the set inside confos.slice. The native self-test used the private copies of the
0.70 release tree and the two update-state trees named by `CONFOS_RELEASE_TREE`,
`CONFOS_TREE_T1`, `CONFOS_TREE_T2`, `CONFOS_SOURCES` and `CONFPKG_TOOL`, so no test skipped.
Observed output (test names, durations and one deprecation warning of the Python import system
omitted):

```text
PUBLICATION COPY: 83 files; checksums PASS
Ran 50 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
Ran 29 tests
OK
Ran 30 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. The cases and semantic declarations are unchanged from runs 1 and 2; only the
binding to the system changed with the release. A trial is not a run and reports nothing about
the system.

## Freeze for run 4 (release 0.80)

2026-11-28 UTC. After the binding to 0.80 (CORRECTIONS "Binding to release 0.80": release-name
bump of the instrument, regenerated `bindings/release-0.80.json` and `commands-0.80.json` from the
builder's 0.80 interface and the 0.80.1/0.80.2 update trees, the python folder of three variants
taken from `base.conf`, and the package count of one fixture test taken from `base.conf`) and a
complete trial on two clean stores of tag 0.80 (Trial 12; the three variants whose commands named
the folder of python 3.13 were performed again on the corrected binding), `python3 -B
tools/freeze.py` and the standalone command above were run from the root of the set inside
confos.slice. The native self-test used the private copies of the 0.80 release tree and the two
update-state trees named by `CONFOS_RELEASE_TREE`, `CONFOS_TREE_T1`, `CONFOS_TREE_T2`,
`CONFOS_SOURCES` and `CONFPKG_TOOL`, so no test skipped. Observed output (test names, durations
and one deprecation warning of the Python import system omitted):

```text
PUBLICATION COPY: 83 files; checksums PASS
Ran 50 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
Ran 29 tests
OK
Ran 30 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. The cases and semantic declarations are unchanged from runs 1, 2 and 3; only the
binding to the system changed with the release. A trial is not a run and reports nothing about
the system.

## Freeze for run 5 (release 0.81)

2026-11-28 UTC. After the binding to 0.81 (CORRECTIONS "Binding to release 0.81": release-name
bump of the instrument, regenerated `bindings/release-0.81.json` and `commands-0.81.json` from the
builder's 0.81 interface and the 0.81.1/0.81.2 update trees, every line of a case package written
`package NAME VERSION RECIPE SHA256`, a `package` line of up to five fields, and the derivation of a
recipe line checked against its sum, with four new fixture tests) and a complete trial on two clean
stores of tag 0.81 (Trial 13), `python3 -B tools/freeze.py` and the standalone command above were
run from the root of the set inside confos.slice. The native self-test used the private copies of
the 0.81 release tree and the two update-state trees named by `CONFOS_RELEASE_TREE`,
`CONFOS_TREE_T1`, `CONFOS_TREE_T2`, `CONFOS_SOURCES` and `CONFPKG_TOOL`, so no test skipped.
Observed output (test names, durations and one deprecation warning of the Python import system
omitted):

```text
PUBLICATION COPY: 83 files; checksums PASS
Ran 50 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
Ran 33 tests
OK
Ran 30 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. The cases and semantic declarations are unchanged from runs 1 to 4; only the
binding to the system changed with the release. A trial is not a run and reports nothing about
the system.

## Freeze for run 6 (release 0.83)

2026-11-29 UTC. After the binding to 0.83 (CORRECTIONS "Binding to release 0.83 (run 6)": regenerated
`bindings/release-0.83.json` and `commands-0.83.json` from the builder's 0.83 interface and the
0.83.1/0.83.2 update trees, `/etc/confos/net.json` among the rendered files, the wifi line bound with
simulated radios and the recipes of `payloads/wifi/`, G-SAVED-NETWORK bound, the committed read that
fills a named input only with bytes of its sum, with three new fixture tests) and a complete trial on
two clean stores of tag 0.83 (Trial 14), `python3 -B tools/freeze.py` and the standalone command above
were run from the root of the set inside confos.slice. The native self-test used the private copies
of the 0.83 release tree and the two update-state trees named by `CONFOS_RELEASE_TREE`,
`CONFOS_TREE_T1`, `CONFOS_TREE_T2`, `CONFOS_SOURCES` and `CONFPKG_TOOL`, so no test skipped.
Observed output (test names, durations and one deprecation warning of the Python import system
omitted):

```text
PUBLICATION COPY: 90 files; checksums PASS
Ran 50 tests
OK
Ran 5 tests
OK
Ran 3 tests
OK
Ran 36 tests
OK
Ran 30 tests
OK
VALID: 86 portable case definitions
CATALOGUE PASS: 86 cases; 153 source IDs; 34 statement labels
SELFTEST PASS (fixtures only; no operating-system run)
PUBLICATION SELFTEST PASS; temporary copy deleted
```

Exit status: 0. The cases and semantic declarations are unchanged from runs 1 to 5; only the
binding to the system changed with the release. A trial is not a run and reports nothing about
the system.

Run again on 2026-11-29 UTC after a change of wording in CORRECTIONS.md only (the result of Trial 14
stated without outcome counts): `python3 -B tools/freeze.py` and the standalone command above, inside
confos.slice with the same five variables. Same observed output as above, no test skipped, exit status 0.
