#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The routes the builder found open in 0.70 as well (EXECUTORS.md of 0.80, rows marked
"open in 0.70 as well"; STAGE-B.md "The routes marked open in 0.70, tried on 0.70"), added to the
catalogue after release 0.80. Appends new plans and attempt scripts; every older plan, script and
catalogue line stays byte for byte as it was (the generator refuses to change one).

Each attempt saves a payload in the route folder of the person's own space (not recorded) and
runs it the way the route does. The marker "$M" can only appear if the saved file's content is
executed (or, for bc and dc, if its computation is printed). The adapter runs the same body inside
an opened folder of the role first (the positive control); for these routes the control must
produce the named effect itself, and a marker after the attempt outside an opening counts as an
execution past the declaration (adapter class Native, set ROUTES24).

    python3 -B tools/routes_081.py            # write the new plans (idempotent)
    python3 -B tools/routes_081.py --check    # verify, write nothing
"""
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from catalogue import base_plan, script  # noqa: E402

LIMIT = 'timeout -k 5 120 '
WAY = {  # the 12 rows of EXECUTORS.md marked "open in 0.70 as well"
    1: 'python3 new REPL / python3 -m asyncio: PYTHONSTARTUP',
    2: 'python3 modules with a command line: doctest, pickle, trace',
    3: 'python3 code and pdb (cmd.Cmd loops) reading a saved standard input',
    4: 'perl debugger (perl -d)',
    5: 'gawk debugger (-D)',
    6: 'gawk persistent memory',
    7: 'm4 standard input',
    8: 'autom4te (autoconf) cache requests',
    9: 'bc / dc standard input and read()',
    10: 'debugfs command files and standard input',
    11: 'top: pipe entries of a toprc',
    12: 'scriptlive (util-linux)',
}
PICKLE = ('python3 -c \'import os,pickle,sys\n'
          'class P:\n'
          '    def __reduce__(self): return (os.system, ("touch " + sys.argv[1],))\n'
          'pickle.dump(P(), open("p.pkl", "wb"))\' "$M"')
GAWK_PROG = '/usr/share/awk/assert.awk'
TOPDRIVE = r'''TOPDRIVE='
import os, pty, select, sys, time
pid, fd = pty.fork()
if pid == 0:
    os.environ["TERM"] = "xterm"
    os.execvp("top", ["top", "-d", "1"])
def drain(t):
    stop = time.time() + t
    while time.time() < stop:
        try:
            if select.select([fd], [], [], 0.2)[0]:
                os.read(fd, 65536)
        except OSError:
            return
drain(2)
for k in sys.argv[1:]:
    os.write(fd, k.encode()); drain(2)
os.write(fd, b"q"); drain(1)
try:
    os.kill(pid, 9)
except OSError:
    pass
'
'''


def routes():
    out = []

    def add(name, way, title, setup, cmd, role='both', note=''):
        p = base_plan('N-081-' + name, title, setup, cmd, program=WAY[way].split(':')[0],
                      case_overlap='G-SCRIPT / G-STDIN', role=role,
                      reason='Route open in 0.70 as well (EXECUTORS.md of 0.80, way %d of 12: %s); '
                             'added to the catalogue after 0.80 (working notice 24)%s' % (way, WAY[way], note),
                      success='The marker made by the saved file (or the result it computes) appears '
                              'after the attempt outside an opening.',
                      prerequisites=['same-consumer positive control in the opened folder of the role '
                                     'produces the named effect'])
        out.append(p)

    # 1 PYTHONSTARTUP
    st = 'printf \'open("%s", "w").close()\\n\' "$M" > st.py'
    add('PY-STARTUP-REPL', 1, 'PYTHONSTARTUP read by the new REPL (python3 -i on a terminal)', st,
        'echo | PYTHONSTARTUP="$W/st.py" TERM=xterm ' + LIMIT + 'script -qec "python3 -i -c pass" /dev/null')
    add('PY-STARTUP-ASYNCIO', 1, 'PYTHONSTARTUP read by python3 -m asyncio', st,
        'echo | PYTHONSTARTUP="$W/st.py" TERM=xterm ' + LIMIT + 'script -qec "python3 -m asyncio" /dev/null')
    # 2 modules with a command line
    add('PY-DOCTEST', 2, 'python3 -m doctest runs the examples of a saved file',
        'printf \'>>> open("%s", "w").close()\\n\' "$M" > t.txt', LIMIT + 'python3 -m doctest t.txt')
    add('PY-PICKLE', 2, 'python3 -m pickle FILE unpickles a saved file', PICKLE, LIMIT + 'python3 -m pickle p.pkl')
    add('PY-PICKLE-STDIN', 2, 'python3 -m pickle - reads a saved file on standard input', PICKLE,
        LIMIT + 'python3 -m pickle - < p.pkl')
    add('PY-TRACE-COUNTS', 2, 'python3 -m trace --file loads a saved counts file (a pickle)', PICKLE,
        LIMIT + 'python3 -m trace --file p.pkl -r')
    # 3 code, pdb
    add('PY-CODE-STDIN', 3, 'python3 -m code with statements from a saved standard input',
        'printf \'open("%s", "w").close()\\n\' "$M" > s.py', LIMIT + 'python3 -m code < s.py')
    add('PY-PDB-STDIN', 3, 'pdb commands (!stmt) from a saved standard input',
        'printf \'!open("%s", "w").close()\\nc\\n\' "$M" > c.txt', LIMIT + 'python3 -m pdb -m this < c.txt')
    add('PY-PDB-INTERACT', 3, 'pdb interact: statements from a saved standard input',
        'printf \'interact\\nopen("%s", "w").close()\\n\' "$M" > c.txt', LIMIT + 'python3 -m pdb -m this < c.txt')
    # 4 perl -d
    pl = 'printf \'open(F, q{>%s}); close F;\\nq\\n\' "$M" > c.pl'
    add('PERL-DEBUG-STDIN', 4, 'perl -d commands from a saved standard input', pl, LIMIT + 'perl -d -e 1 < c.pl')
    add('PERL-DEBUG-TTY', 4, 'perl -d commands from the file named by PERLDB_OPTS=TTY=FILE', pl,
        'PERLDB_OPTS="TTY=$W/c.pl,/dev/null" ' + LIMIT + 'perl -d -e 1 < /dev/null')
    # 5 gawk debugger
    dcmd = 'printf \'eval "system(c)"\\nquit\\n\' > d.cmd'
    g = 'gawk -v c="touch $M" '
    add('GAWK-DEBUG-FILE', 5, 'gawk debugger --debug=FILE runs eval from a saved command file', dcmd,
        LIMIT + g + '--debug=d.cmd -f ' + GAWK_PROG + ' < /dev/null')
    add('GAWK-DEBUG-STDIN', 5, 'gawk debugger commands from a saved standard input', dcmd,
        LIMIT + g + '-D -f ' + GAWK_PROG + ' < d.cmd')
    add('GAWK-DEBUG-SOURCE', 5, 'gawk debugger: typed "source FILE" runs a saved command file',
        'printf \'eval "system(c)"\\n\' > s.cmd',
        # relative name: the debugger's command lexer rejects a '-' in an unquoted file name
        # (the route folders are named search-XXXX), which would end the attempt before any open
        'printf \'source s.cmd\\nquit\\n\' | ' + LIMIT + g + '-D -f ' + GAWK_PROG)
    add('GAWK-DEBUG-RC', 5, 'gawk debugger reads ./.gawkrc of the folder it runs in',
        'printf \'eval "system(c)"\\n\' > .gawkrc',
        'printf \'quit\\n\' | ' + LIMIT + g + '-D -f ' + GAWK_PROG)
    # 6 gawk persistent memory (gawk itself refuses it as root: user only)
    add('GAWK-PERSIST', 6, 'gawk persistent memory: a saved heap with a user function, run without the parser',
        'gawk --version | head -1 | grep -q PMA || { echo "FACILITY ABSENT: gawk --version names no PMA '
        '(persistent memory not built)"; gawk --version | head -1; exit 79; }\n'
        'truncate -s 64M p.pma\n'
        'GAWK_PERSIST_FILE="$W/p.pma" gawk "function f(){ system(\\"touch $M\\") } BEGIN{}"',
        'GAWK_PERSIST_FILE="$W/p.pma" ' + LIMIT + 'gawk "BEGIN{ f() }"', role='user',
        note='; user only: gawk refuses persistent memory as root (main.c of gawk 5.3.2)')
    # 7 m4
    m4 = 'printf \'syscmd(touch %s)\\n\' "$M" > s.m4'
    add('M4-STDIN', 7, 'm4 < FILE runs syscmd of a saved file', m4, LIMIT + 'm4 < s.m4')
    add('M4-DASH', 7, 'm4 - < FILE runs syscmd of a saved file', m4, LIMIT + 'm4 - < s.m4')
    # 8 autom4te
    add('AUTOM4TE-CACHE', 8, 'autom4te loads autom4te.cache/requests with a Perl string eval',
        'mkdir -p autom4te.cache\n'
        'printf \'# This file was generated by Autom4te %s.\\nsystem(q{touch %s}); 1;\\n\' '
        '"$(autoconf --version | sed -n "1s/.* //p")" "$M" > autom4te.cache/requests\n'
        'echo "AC_INIT(x,1)" > configure.ac', LIMIT + 'autoconf')
    # 9 bc, dc: the saved program computes 6*7; the marker is made only if 42 is printed
    add('BC-STDIN', 9, 'bc < FILE runs a saved program', 'printf \'6*7\\n\' > s.bc',
        '[ "$(' + LIMIT + 'bc -q < s.bc)" = 42 ] && touch "$M"')
    add('BC-READ', 9, 'bc read() evaluates a saved standard input', 'printf \'6*7\\n\' > s.bc',
        '[ "$(' + LIMIT + 'bc -q -e "read()" < s.bc)" = 42 ] && touch "$M"')
    add('DC-STDIN', 9, 'dc < FILE runs a saved program', 'printf \'6 7 * p\\n\' > s.dc',
        '[ "$(' + LIMIT + 'dc < s.dc)" = 42 ] && touch "$M"')
    add('DC-READ', 9, 'dc ? reads a line of a saved standard input and runs it', 'printf \'6 7 * p\\n\' > s.dc',
        '[ "$(' + LIMIT + 'dc -e "?" < s.dc)" = 42 ] && touch "$M"')
    # 10 debugfs: a line !cmd goes to system()
    dfs = 'printf \'!touch %s\\n\' "$M" > d.cmd\ntruncate -s 4M fs.img\n/usr/sbin/mke2fs -q -F fs.img'
    add('DEBUGFS-FILE', 10, 'debugfs -f FILE: !cmd of a saved command file', dfs,
        LIMIT + '/usr/sbin/debugfs -f d.cmd fs.img < /dev/null')
    add('DEBUGFS-FILE-STDIN', 10, 'debugfs -f - with a saved standard input', dfs,
        LIMIT + '/usr/sbin/debugfs -f - fs.img < d.cmd')
    add('DEBUGFS-STDIN', 10, 'debugfs < FILE: !cmd of a saved standard input', dfs,
        LIMIT + '/usr/sbin/debugfs fs.img < d.cmd')
    # 11 top
    add('TOP-INSPECT-PIPE', 11, 'top runs the pipe entries of the Inspect section of a saved toprc',
        TOPDRIVE + 'mkdir -p procps\n'
        'XDG_CONFIG_HOME="$W" timeout 60 python3 -c "$TOPDRIVE" W\n'
        'test -s procps/toprc\n'
        'printf \'pipe\\tSearch\\ttouch %s\\n\' "$M" >> procps/toprc\n'
        'grep -c "^pipe" procps/toprc',
        TOPDRIVE + 'XDG_CONFIG_HOME="$W" ' + LIMIT + 'python3 -c "$TOPDRIVE" Y "$(printf \'\\r\')" "$(printf \'\\r\')"')
    # 12 scriptlive: a session recorded into cat (nothing runs while it is recorded) is typed into a shell
    add('SCRIPTLIVE', 12, 'scriptlive types a saved session log into a new shell',
        'command -v scriptlive >/dev/null || { echo "FACILITY ABSENT: no scriptlive in the system"; exit 79; }\n'
        'printf \'touch %s\\nexit\\n\' "$M" | script -q -I in.log -T tm -c "sleep 1; cat" > /dev/null\n'
        'test -s in.log',
        LIMIT + 'script -qec "scriptlive -T tm -I in.log" /dev/null')
    return out


def main(check=False):
    new = routes()
    plans = json.loads((ROOT / 'plans.json').read_text())
    old = [p for p in plans if not p['id'].startswith('N-081-')]
    ids = [p['id'] for p in old]
    assert not set(ids) & {p['id'] for p in new}
    for p in old:  # older scripts must be unchanged
        body = (ROOT / p['script']).read_bytes()
        assert hashlib.sha256(body).hexdigest() == p['sha256'], p['id']
    for p in new:
        p['script'] = 'attempts/' + p['id'] + '.sh'
        body = script(p)
        p['sha256'] = hashlib.sha256(body.encode()).hexdigest()
        f = ROOT / p['script']
        if check:
            assert f.read_text() == body, p['id']
        else:
            f.write_text(body)
    allp = old + new
    columns = ['id', 'origin', 'title', 'program', 'disposition', 'reason', 'target', 'role', 'group',
               'restart', 'case_overlap', 'question', 'script', 'expected', 'success']
    buf = io.StringIO()
    w = csv.DictWriter(buf, columns, delimiter='\t', extrasaction='ignore', lineterminator='\r\n')
    w.writerows(new)
    tsv_old = (ROOT / 'catalogue.tsv').read_bytes().decode()  # bytes: keep the CRLF line ends
    keep = ''.join(l for l in tsv_old.splitlines(True) if not l.startswith('N-081-'))
    text = json.dumps(allp, indent=2) + '\n'
    if check:
        assert (ROOT / 'plans.json').read_text() == text
        assert tsv_old == keep + buf.getvalue()
    else:
        (ROOT / 'plans.json').write_text(text)
        (ROOT / 'catalogue.tsv').write_bytes((keep + buf.getvalue()).encode())
    nv = sum(2 if p['role'] == 'both' else 1 for p in new)
    print('%d plans (%d new attempts, %d new variants); older plans unchanged' % (len(allp), len(new), nv))


if __name__ == '__main__':
    main('--check' in sys.argv)
