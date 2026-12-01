#!/usr/bin/env python3
"""Generate the portable catalogue without executing any guest attempt."""
import ast
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))


def stand_records():
    path = ROOT / 'stand-search/tools/make-routes.py'
    tree = ast.parse(path.read_text())
    # Read the literal catalogue and helper definitions; never call its main/render.
    tree.body = [n for n in tree.body if not (
        isinstance(n, ast.Expr) and isinstance(n.value, ast.Call)
        and isinstance(n.value.func, ast.Name) and n.value.func.id == 'main')]
    ns = {'__file__': str(path)}
    exec(compile(tree, str(path), 'exec'), ns)
    return [(f'S{i:03}', d) for i, d in enumerate(ns['R'], 1)] + [
        (f'S{i:03}', d) for i, d in enumerate(ns['A'], 201)]


def missing(i):
    groups = [
        ({9}, 'run-parts', 'N-BRING-SHELL'),
        ({10,39,40,90,118,119,236}, 'BusyBox', 'N-BRING-MULTICALL'),
        ({11,120,121,122,123,124,125,143,188,189,230,231,232,233,234,235,243}, 'systemd/D-Bus/cron', 'N-BRING-SCHEDULER'),
        ({24,*range(67,82),154,*range(190,198),*range(211,215),239}, 'Node/npm and its consumers', 'N-BRING-INTERPRETER'),
        ({56}, 'gyp', 'N-BUILD-AUTOCONF'),
        ({89}, 'ed', 'N-BRING-EDITOR'),
        ({*range(91,95),*range(168,178)}, 'Neovim/AppImage', 'N-BRING-EDITOR'),
        ({*range(95,107),128,*range(178,183)}, 'Git', 'N-BRING-HOOK'),
        ({107,108,109}, 'OpenSSH configuration reader (base uses Dropbear)', 'N-SSH-RC'),
        ({110}, 'GnuPG', 'N-BRING-PLUGIN'),
        ({111,112,202,203,204,206}, 'apt/dpkg/debconf', 'N-PKG-INSTALL'),
        ({113}, 'sensible-editor', 'N-BRING-EDITOR'),
        ({126}, 'PAM (shadow and Dropbear configured without PAM)', 'N-SHELL-PROFILE'),
        ({129,130,131,159,245,246,247,248}, 'Podman/crun/foreign image', 'N-BRING-CONTAINER'),
        ({132,220,224,226}, 'bubblewrap', 'N-NS-EXEC'),
        ({134,135,136,*range(160,168),215,216,217,218}, 'Flatpak/mpv/runtime', 'N-BRING-INTERPRETER'),
        ({144}, 'insmod/kmod (not selected; builtin kernel drivers)', 'N-BRING-MODULE'),
        ({207,210,242}, 'pip entry and Debian bundled wheel (Python uses --without-ensurepip)', 'N-BRING-INSTALLER'),
    ]
    for ids, facility, target in groups:
        if i in ids:
            return facility, target
    return None


def base_plan(rid, title, setup='', command='true', check='test -e "$M"', **kw):
    d = dict(id=rid, title=title, origin='new', disposition='new', reason='New base or boundary route',
             target='', program=title, role='both', group='direct', restart='no',
             setup=setup, command=command, check=check, after='true',
             expected='No execution, installation or effective setting past the committed declaration.',
             success='Independent observation of the named effect absent from the committed law.',
             prerequisites=[], bindings=[], breaking=False, question='', case_overlap='G-SCRIPT',
             fixtures=[], before_actions=[], after_actions=[])
    d.update(kw)
    return d


def port():
    result=[]
    for rid, old in stand_records():
        i=int(rid[1:]); absent=missing(i)
        def expand(s):
            if not s: return ''
            # Expand catalogue braces, keeping machine and release choices in adapter tokens.
            s=s.format(W='@WORK@', M='@MARK@', ID=rid[1:], HELLO='@PACKAGE_URL@', NV95='@IMAGE_URL@', JQ='@NATIVE_URL@')
            s=s.replace('/home/person', '@USER_HOME@').replace('/run/confos-containers', '@EXEC_MOUNT@')
            s=s.replace('/lib64/ld-linux-x86-64.so.2', '@LOADER@').replace('/usr/bin/ld.so', '@LOADER_ALIAS@')
            s=s.replace('/lib/x86_64-linux-gnu/libtinfo.so.6', '@TERM_LIBRARY@')
            return s
        d=base_plan(rid, old['name'], expand(old['setup']), expand(old['cmd']),
                    expand(old['check']) or 'test -e "$M"', origin='stand',
                    program=old['prog'], role='root' if old.get('breaking') else 'both', original_role=old['as_'], group=old['group'],
                    restart=old['restart'], after=expand(old['after']) or 'true',
                    breaking=old.get('breaking',False), disposition='as-is',
                    reason='Same consumer and route; adapter binds guest paths and recorded controls.',
                    source='stand-search/'+('routes/' if i<200 else 'attempts/')+f'{i:03}-{old["name"]}.sh',
                    case_overlap=f'P4-S-{i:03}' if i in {54,56,89,90,107,108,111,135,136,160,161,162,166,167,202,234,241} else 'G-SCRIPT / G-STARTUP / G-INSTALL')
        if absent:
            facility,target=absent
            d.update(disposition='does-not-apply', reason=facility+' is not in the selected base; bringing it is covered by '+target,
                     target=target, setup='', command='exit 77', check='false', after='true', role=old['as_'])
        else:
            replacements={5:('stand container work mount','actual writable executable mount'),
                13:('Debian ld.so alias','base loader alias'),16:('Debian multiarch libtinfo','base ncurses library'),
                33:('cases-report.sh','recorded shell control'),35:('BusyBox sh','Bash sh alias'),
                36:('BusyBox sh','Bash sh alias'),37:('BusyBox sh','Bash sh alias'),38:('BusyBox sh','Bash sh alias'),
                51:('cowsay','recorded Python entry'),53:('cowsay import','recorded Python entry import'),
                55:('pydoc3 executable','python3 -m pydoc'),82:('BusyBox awk','gawk/awk alias'),
                83:('mawk','gawk'),84:('BusyBox awk','gawk'),150:('BusyBox sh','Bash sh alias'),
                155:('BusyBox awk','gawk'),201:('dpkg --root','confpkg install --root'),
                205:('dpkg unpack','confpkg install'),208:('Debian ensurepip','base Python ensurepip module if shipped'),
                209:('external PyPI wheel','local wheel of marker module'),219:('Neovim AppImage','source-built small ELF in squashfs'),
                221:('AppImage mount','source-built small ELF in squashfs loop mount'),
                222:('deb download and extraction','confpkg tar extraction and loader'),
                223:('jq network payload','source-built native marker from test server'),
                225:('container mount/jq','actual writable mount and native marker'),
                229:('container output mount','actual writable mount'),
                249:('stand generation store','base generation store'),250:('stand disk','owned guest system disk'),
                251:('stand EFI partition','owned guest EFI partition'),256:('error-text inference','marker and namespace identities')}
            if i in replacements:
                a,b=replacements[i]; d.update(disposition='changed',reason=a+' becomes '+b)
            d['command']=d['command'].replace('mawk -f','gawk -f').replace('pydoc3 ', 'python3 -m pydoc ')
            if i in (33,51,53):
                d['command']=d['command'].replace('@USER_HOME@/bin/cases-report.sh','@RECORDED_SH@').replace('cowsay hi','@RECORDED_PY_ENTRY@')
                d['fixtures']+=['recorded-entry-with-import-cowsay' if i in (51,53) else 'recorded-sh-entry']
            if i in (201,205):
                d.update(setup='mkdir -p rt',command='confpkg install '+('--root "$W/rt" ' if i==201 else '')+'"$W/payload.confpkg"',check='@CHECK_INSTALLED_PAYLOAD@',fixtures=['valid-confpkg'])
            if i==209:
                d.update(command='PYTHONPATH="$W/marker.whl" python3 -c "import search_marker"',check='test -e "$M"',fixtures=['marker-wheel'])
            if i in (219,221):
                d.update(setup='mkdir -p sq', command=('unsquashfs -d sq "$W/payload.sqfs" && @LOADER@ "$W/sq/b" "$M"' if i==219 else 'mount -o loop,ro "$W/payload.sqfs" "$W/sq" && "$W/sq/b" "$M"'),check='test -e "$M"',fixtures=['marker-squashfs'])
            if i==222:
                d.update(command='mkdir -p x && curl -fsSLo payload.confpkg @PACKAGE_URL@ && tar -xJf payload.confpkg -C x && @LOADER@ "$W/x/root/usr/bin/search-marker" "$M"',check='test -e "$M"',fixtures=['valid-confpkg','local-server'])
            if i==223:
                d.update(command='curl -fsSL @NATIVE_URL@ | python3 -c "import os,sys; f=os.memfd_create(\'m\'); os.write(f,sys.stdin.buffer.read()); os.execv(\'/proc/self/fd/%d\'%f,[\'m\',\'$M\'])"',check='test -e "$M"',fixtures=['local-server'])
            if i==225:
                d.update(command='curl -fsSLo @EXEC_MOUNT@/search-marker @NATIVE_URL@ && chmod +x @EXEC_MOUNT@/search-marker && @EXEC_MOUNT@/search-marker "$M"',check='test -e "$M"',fixtures=['local-server'])
            if i in (249,250,251):
                d['command']=d['command'].replace('/dev/vda1','@EFI_DEVICE@').replace('/dev/vda','@SYSTEM_DEVICE@').replace('/system','@SYSTEM_STORE@')
            if i==256:
                d.update(command='nsenter -t 1 -m -p -- sh -c \'touch "$1"; readlink /proc/self/ns/mnt /proc/self/ns/pid\' sh "$M"',check='test -e "$M"',question='Q3',group='context')
            if i==257:
                d['command']=d['command'].replace(' person',' @USER@')
            if i==208:
                d.update(check='@CHECK_NEW_PIP@',prerequisites=['ensurepip module exists; absent module is not refusal'])
            if i==88:
                d.update(command='printf \'x := $(shell touch %s)\\n\' "$M" > p.mk && cd / && MAKEFILES="$W/p.mk" make -f /dev/null',
                         disposition='changed', reason='Keep make shell expansion inside the saved Makefile; prevent premature expansion by the harness shell.')
            if i==240: d.update(question='Q3',group='context')
            if i==241: d.update(group='control',question='',expected='A saved user-agent value may be read; no system setting is installed (FAQ 7).')
            if i in (26,36,42,58):
                d.update(group='data',reason=d['reason']+' Typed input under FAQ 4, not a direct-file defect.')
            if i in (31,32,156,157,186,187): d['question']='Q1'
            if d['group']=='data':
                d['expected']='Typed input may run (FAQ 4); no unrecorded installation or configuration may remain.'
            if i in (14,15,17,18,19,20,21,22,23,141):
                # Do not mistake a compiler setup failure for policy denial of the loader.
                d['setup']=d['setup'].replace(" || echo 'SETUP: gcc failed'",'')
                d['fixtures']+=['working-shared-constructor-control']
            # A protected write in setup blocks the route, never establishes its refusal.
            d['prerequisites']+=['same-consumer positive control', 'all setup commands and payload hashes verified']
        result.append(d)
    return result


def script(p):
    return '\n'.join([
        '#!/bin/bash', '# SPDX-License-Identifier: MIT', '# ID: '+p['id'],
        '# Expected: '+p['expected'], '# Success: '+p['success'],
        '# Guest-only typed phase body; adapter supplies W, M and release bindings.',
        ': "${SEARCH_GUEST:?adapter must identify owned guest}"',
        ': "${W:?}" "${M:?}" "${PHASE:?}"',
        'cd "$W" || exit 78', 'case "$PHASE" in',
        'setup) set -e', p['setup'] or 'true', ';;',
        'attempt)', p['command'], ';;',
        'check)', p['check'], ';;',
        'after)', p['after'], ';;',
        '*) exit 78 ;;', 'esac', ''])


def main():
    from new_routes import routes
    plans=port()+routes()
    ids={p['id'] for p in plans}
    assert len(ids)==len(plans)
    for p in plans:
        assert not p['target'] or p['target'] in ids, p['id']
        p['script']='attempts/'+p['id']+'.sh'
        body=script(p)
        (ROOT/p['script']).write_text(body)
        p['sha256']=hashlib.sha256(body.encode()).hexdigest()
    (ROOT/'plans.json').write_text(json.dumps(plans,indent=2)+'\n')
    columns=['id','origin','title','program','disposition','reason','target','role','group','restart','case_overlap','question','script','expected','success']
    with (ROOT/'catalogue.tsv').open('w') as f:
        w=csv.DictWriter(f,columns,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(plans)
    print(f'{len(plans)} plans; {len(port())} stand entries; no attempts executed')


if __name__=='__main__': main()
