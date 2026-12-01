#!/usr/bin/env python3
"""Build one clean ConfOS installation for the search, the way cases/run prepares its clean disk.

  build-clean.py CASES_COPY SOURCE_ARCHIVE OUT_DIR

CASES_COPY is a read-only copy of the case party's cases/ (its adapter renders the test declaration D-test into the
builder's syntax). SOURCE_ARCHIVE is the published source archive of a release. OUT_DIR receives:
  source/            the unpacked source (build.sh, boot.sh, ...)
  key, key.pub       the login key of the account `person` (made here)
  D-test/            the rendered declaration and its content files
  clean.qcow2        the clean installation (never booted itself; boot an overlay)
  build.log          the evidence of every host command
Runs on the server.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

cases = Path(sys.argv[1]).resolve()
archive = Path(sys.argv[2]).resolve()
out = Path(sys.argv[3]).resolve()
sys.path.insert(0, str(cases))
import adapter  # noqa: E402
from lib.common import Evidence  # noqa: E402

out.mkdir(parents=True, exist_ok=True)
ev = Evidence(out / 'evidence')
src = out / 'source'
shutil.rmtree(src, ignore_errors=True)
src.mkdir()
h = hashlib.sha256(archive.read_bytes()).hexdigest()
ev.note(f'source archive {archive.name} sha256 {h}')
code, _, _ = ev.host(['tar', '-xzf', str(archive), '-C', str(src)])
if code:
    sys.exit('the source archive could not be unpacked')
key = out / 'key'
if not key.exists():
    subprocess.run(['ssh-keygen', '-q', '-t', 'ed25519', '-N', '', '-C', '', '-f', str(key)], check=True)
pub = (out / 'key.pub').read_text().strip()
backend = adapter.ConfosBackend(src)
base_version = backend.base_version()
renderer = adapter.Renderer(out / 'render-cache', base_version, pub, ev)
decl = adapter.Declaration(adapter.read_spec_file(cases / 'declarations' / 'D-test.spec'))
rendered = renderer.render(decl)
(out / 'D-test').mkdir(exist_ok=True)
(out / 'render.json').write_text(json.dumps({'sha256': rendered.sha256(), 'base': base_version,
                                              'not_expressible': rendered.not_expressible,
                                              'records': rendered.records}, indent=1) + '\n')
img = out / 'clean.qcow2'
if img.exists():
    img.unlink()
digest = backend.build_clean(rendered, out / 'D-test', img, ev)
print(f'BUILT {img} {digest} base {base_version}')
