#!/usr/bin/env python3
"""Print the route and attempt IDs per program (from the script headers). Used to write PROGRAMS.md."""
import re
from pathlib import Path

S = Path(__file__).resolve().parent.parent
by = {}
for d in ('routes', 'attempts'):
    for f in sorted((S / d).glob('*.sh')):
        t = f.read_text()
        i = re.search(r'^# ID: (.*)$', t, re.M).group(1)
        p = re.search(r'^# PROGRAM: (.*)$', t, re.M).group(1)
        by.setdefault(p, []).append(i)
for p in sorted(by):
    print(f'{p}: {" ".join(by[p])}')
