#!/usr/bin/env python3
"""compare-results.py OLD.tsv NEW.tsv: print every ID whose result (RAN/REFUSED/ERROR) differs, and new or gone IDs."""
import sys


def load(p):
    try:
        lines = open(p).read().splitlines()
    except OSError:
        return {}
    head = lines[0].split('\t')
    return {d['id']: d for d in (dict(zip(head, l.split('\t'))) for l in lines[1:] if l.strip())}


old, new = load(sys.argv[1]), load(sys.argv[2])
changed = 0
for k in sorted(set(old) | set(new)):
    a = old.get(k, {}).get('result', '(absent)').split(' ')[0]
    b = new.get(k, {}).get('result', '(absent)').split(' ')[0]
    if a != b:
        changed += 1
        d = new.get(k) or old.get(k)
        print(f"CHANGED {k} {d['program']} [{d['group']}]: {a} -> {b}  {new.get(k, {}).get('reason', '')[:150]}")
print(f'{changed} of {len(set(old) | set(new))} results changed ({sys.argv[1]} -> {sys.argv[2]})')
