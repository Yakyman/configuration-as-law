#!/usr/bin/env python3
"""Run route scripts, each on its own fresh overlay of a clean installation (server side).

  run-routes.py RDIR RELEASE OUTDIR [ROUTES_DIR] [--only ID,ID] [--fresh-each|--shared]

RDIR is a folder made by build-clean.py (clean.qcow2, key, source/, render.json). For every routes/NNN-*.sh:
start a fresh overlay (tools/vm.sh start), send the script as a typed command over SSH (as the ordinary account,
or through `sudo -n bash -c` for AS: root) with PHASE=try; for RESTART: reboot, restart the guest and send it again
with PHASE=check; for RESTART: login, send it again in a new SSH login with PHASE=check; stop the overlay.
Writes OUTDIR/NNN-name.txt (every command, UTC times, raw output) and OUTDIR/results.tsv.
"""
import datetime
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
argv = sys.argv[1:]
only = None
if '--only' in argv:
    i = argv.index('--only')
    only = set(argv[i + 1].split(','))
    del argv[i:i + 2]
args = [a for a in argv if not a.startswith('--')]
R, release, out = Path(args[0]).resolve(), args[1], Path(args[2]).resolve()
routes = Path(args[3]).resolve() if len(args) > 3 else HERE.parent / 'routes'
out.mkdir(parents=True, exist_ok=True)
VM = str(HERE / 'vm.sh')
NAME = 'routes'


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sh(argv, timeout=900):
    t0 = utc()
    try:
        p = subprocess.run(argv, capture_output=True, timeout=timeout)
        return t0, utc(), p.returncode, p.stdout.decode(errors='replace'), p.stderr.decode(errors='replace')
    except subprocess.TimeoutExpired as e:
        return t0, utc(), 124, (e.stdout or b'').decode(errors='replace'), (e.stderr or b'').decode(errors='replace') + '\n[harness] timeout'


def headers(text):
    h = {}
    for line in text.splitlines():
        m = re.match(r'# (ID|NAME|PROGRAM|GROUP|AS|RESTART|COMMAND|NOTE|CHANNEL|BREAKING-CANDIDATE): ?(.*)$', line)
        if m:
            h[m.group(1)] = m.group(2)
    return h


def send(text, phase, as_):
    body = f'PHASE={phase}\n' + text
    if as_ == 'root':
        cmd = 'sudo -n bash -c ' + shlex.quote(body)
    else:
        cmd = body
    return sh([VM, 'ssh', str(R), NAME, cmd], timeout=300)


def result_of(stdout):
    m = re.findall(r'^RESULT (RAN|REFUSED)(.*)$', stdout, re.M)
    if not m:
        return 'ERROR', 'no RESULT line'
    return m[-1][0], m[-1][1].strip()


rows = []
tsv = out / 'results.tsv'
existing = {}
if tsv.exists():
    for line in tsv.read_text().splitlines()[1:]:
        f = line.split('\t')
        existing[f[0]] = line
for script in sorted(routes.glob('[0-9][0-9][0-9]-*.sh')):
    text = script.read_text()
    h = headers(text)
    if only and h['ID'] not in only:
        continue
    log = []

    def rec(label, r):
        t0, t1, code, so, se = r
        log.append(f'=== {label}  start {t0}  end {t1}  exit {code}\n--- stdout\n{so}\n--- stderr\n{se}\n')
    rec('start fresh overlay', sh([VM, 'start', str(R), NAME], timeout=900))
    if h['AS'] == 'root':
        rec('the account makes the folder of the payload',
            sh([VM, 'ssh', str(R), NAME, f'mkdir -p /home/person/r/{h["ID"]} && chmod 0777 /home/person/r /home/person/r/{h["ID"]}']))
    r1 = send(text, 'try', h['AS'])
    rec(f'PHASE=try as {h["AS"]}', r1)
    res, why = result_of(r1[3])
    note = ''
    if h['RESTART'] == 'reboot':
        before = res
        rr = sh([VM, 'restart', str(R), NAME], timeout=900)
        rec('restart', rr)
        if 'NEW BOOT' not in rr[3]:
            res, why = 'ERROR', 'the restart did not give a new boot'
        else:
            r2 = send(text, 'check', h['AS'])
            rec('PHASE=check after the restart', r2)
            res, why = result_of(r2[3])
        note = f'before the restart: {before}; after: {res}'
    elif h['RESTART'] == 'login':
        before = res
        r2 = send(text, 'check', h['AS'])
        rec('PHASE=check in a new login', r2)
        res, why = result_of(r2[3])
        note = f'first login: {before}; new login: {res}'
    rec('stop overlay', sh([VM, 'stop', str(R), NAME], timeout=120))
    ev = out / f'{script.stem}.txt'
    ev.write_text(f'route {script.name} release {release}\n' + ''.join(f'# {k}: {v}\n' for k, v in h.items())
                  + f'RESULT {res} {why}\n{note}\n\n' + ''.join(log))
    row = '\t'.join([h['ID'], h['PROGRAM'], h['GROUP'], h['AS'], h['RESTART'], h['COMMAND'].replace('\t', ' '),
                     res + ((' ' + note) if note else ''), why.replace('\t', ' ')[:300], f'evidence/{release}/{ev.name}', h.get('CHANNEL', ''), h.get('BREAKING-CANDIDATE', 'no').split(' ')[0]])
    existing[h['ID']] = row
    print(h['ID'], h['NAME'], res, why[:120], flush=True)
    tsv.write_text('id\tprogram\tgroup\tas\trestart\tcommand\tresult\treason\tevidence\tchannel\tbreaking_candidate\n'
                   + ''.join(existing[k] + '\n' for k in sorted(existing)))
