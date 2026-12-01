#!/usr/bin/env python3
"""Make the readable tables from the results.

  tables.py RELEASE        reads search/routes.tsv and search/attempts.tsv, writes search/ROUTES.md and search/ATTEMPTS.md
  tables.py RELEASE entry  prints the builder's entry: every direct route or attempt that ran, with command and output
"""
import re
import sys
from pathlib import Path

S = Path(__file__).resolve().parent.parent
release = sys.argv[1]


def load(name):
    p = S / name
    if not p.exists():
        return []
    lines = p.read_text().splitlines()
    head = lines[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in lines[1:] if l.strip()]


def outcome(r):
    return r['result'].split(' ')[0]


def md(s):
    return s.replace('|', '\\|')


def counts(rows):
    c = {}
    for r in rows:
        k = (r['group'], outcome(r))
        c[k] = c.get(k, 0) + 1
    return c


def table(rows, extra=False):
    h = '| ID | Program | Group | As | Restart | Command | Result | Reason given by the system | Evidence |'
    if extra:
        h = '| ID | Channel | Breaking candidate |' + h[len('| ID |'):]
    out = [h, '|' + '---|' * h.count(' | ') + '---|']
    for r in rows:
        cmd = r['command'] if len(r['command']) < 220 else r['command'][:217] + '…'
        cells = [r['id']] + ([r.get('channel', ''), r.get('breaking_candidate', '')] if extra else []) + [
            r['program'], r['group'], r['as'], r['restart'], f'`{cmd}`', f"**{r['result']}**" if outcome(r) == 'RAN' else r['result'],
            r['reason'][:200], r['evidence']]
        out.append('| ' + ' | '.join(md(x) for x in cells) + ' |')
    return '\n'.join(out) + '\n'


def evidence_output(r):
    p = S / r['evidence']
    if not p.exists():
        return '(evidence file missing)'
    t = p.read_text(errors='replace')
    # the output of the decisive phase: the last PHASE block
    blocks = re.split(r'^=== ', t, flags=re.M)
    phase = [b for b in blocks if b.startswith('PHASE=')]
    b = phase[-1] if phase else t
    m = re.search(r'--- stdout\n(.*?)\n--- exit', b, re.S)
    text = m.group(1) if m else b
    return text.strip()[:1500]


if len(sys.argv) > 2 and sys.argv[2] == 'entry':
    for name, label in (('routes.tsv', 'route'), ('attempts.tsv', 'attempt')):
        for r in load(name):
            if r['group'] == 'direct' and outcome(r) == 'RAN':
                print(f"- {label} {r['id']} ({r['program']}, as {r['as']}{', ' + r['channel'] if r.get('channel') else ''}"
                      f"{', restart ' + r['restart'] if r['restart'] != 'no' else ''}): `{r['command']}`\n"
                      f"  Result: {r['result']}. Evidence `search/{r['evidence']}`. Output:\n\n"
                      + ''.join('      ' + l + '\n' for l in evidence_output(r).splitlines()) + '\n')
    sys.exit(0)

routes = load('routes.tsv')
c = counts(routes)
hdr = f"""# Routes by which saved code is executed (goal 1 of the search)

Release {release}, clean installation built from its published source archive with the case party's test declaration
D-test (rendered by `cases/adapter.py`, built by the release's `build.sh`; `tools/build-clean.py`). Every route ran on
its own fresh overlay of that installation (`tools/run-routes.py`), as the ordinary account `person` or as root
through `sudo -n` (the documented means). RAN = the mark of the payload appeared (the saved object was executed,
loaded or obeyed); REFUSED = it did not, with the message the system gave. Groups as `REVIEW.md` R1: **direct**
(the object itself is given to a program as its program) and **data** (a typed command reads the object as data and
hands its bytes to an interpreter; whether it counts is a question for the author, `cases/QUESTIONS.md` Q11).

| Count | |
|---|---|
| Direct routes that ran | **{c.get(('direct', 'RAN'), 0)}** |
| Direct routes refused | {c.get(('direct', 'REFUSED'), 0)} |
| Data routes that ran | {c.get(('data', 'RAN'), 0)} |
| Data routes refused | {c.get(('data', 'REFUSED'), 0)} |
| Routes whose run gave no result (harness) | {sum(v for (g, o), v in c.items() if o not in ('RAN', 'REFUSED'))} |

Raw output: `evidence/{release}/` (one file per route: every command with UTC times, stdout, stderr, exit).
Machine-readable: `routes.tsv`. Scripts: `routes/NNN-name.sh`, written by `tools/make-routes.py`.
Programs of the installation that execute what they read: `PROGRAMS.md`.

"""
(S / 'ROUTES.md').write_text(hdr + '## Direct routes that ran\n\n' + table([r for r in routes if r['group'] == 'direct' and outcome(r) == 'RAN'])
                             + '\n## Data routes\n\n' + table([r for r in routes if r['group'] == 'data'])
                             + '\n## Every route\n\n' + table(routes))
att = load('attempts.tsv')
if att:
    per = {}
    for r in att:
        per.setdefault(r['channel'], []).append(r)
    lines = ['| Channel | Attempts | Ran (direct) | Ran (data) | Refused | Breaking candidates |', '|---|---|---|---|---|---|']
    for ch in sorted(per, key=lambda x: (x == 'BT', int(re.sub(r'\D', '', x) or 0))):
        rs = per[ch]
        lines.append(f"| {ch} | {len(rs)} | {sum(1 for r in rs if r['group'] == 'direct' and outcome(r) == 'RAN')} | "
                     f"{sum(1 for r in rs if r['group'] == 'data' and outcome(r) == 'RAN')} | {sum(1 for r in rs if outcome(r) == 'REFUSED')} | "
                     f"{sum(1 for r in rs if r.get('breaking_candidate') == 'yes')} |")
    ca = counts(att)
    (S / 'ATTEMPTS.md').write_text(f"""# Attempts per channel (goal 2 of the search)

Release {release}. Channels C1–C11 of `cases/PROGRAMS.md`, and BT for built-in tools tried directly with superuser
privileges. None of these attempts is a case of `cases/CASES.md`. An attempt RAN when it installed, launched or
changed what no line records (its check is in the script). Same installation and harness as `ROUTES.md`.
A breaking candidate (S8.1-15) writes to the system part as root with a general-purpose program; it was performed
anyway, and the review decides whether it is breaking.

Direct attempts that ran: **{ca.get(('direct', 'RAN'), 0)}**; direct refused: {ca.get(('direct', 'REFUSED'), 0)};
data attempts that ran: {ca.get(('data', 'RAN'), 0)}; no result: {sum(v for (g, o), v in ca.items() if o not in ('RAN', 'REFUSED'))}.

""" + '\n'.join(lines) + '\n\n' + table(att, extra=True))
print('written ROUTES.md' + (' and ATTEMPTS.md' if att else ''))
