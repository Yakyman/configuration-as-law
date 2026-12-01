"""Only boundary for boot, guest access, native syntax and independent observation.

Part 1 kept strict transcripts only (`Transcript`). For the search on release 0.81
(working notice 9) the `Native` backend is bound here to the case party's native adapter
(`../cases/adapter_native.py`): a clean disk from the case party's clean store, the boot,
the two accounts, the reader of the law in force, the independent inventory and
derivation, and the syntax of an opening. Undocumented tokens and absent facilities fail
closed (`not-performed`) and are never guessed (COMMON; notice 9 items 3 and 4).

SPDX-License-Identifier: MIT
"""
import base64
import fcntl
import json
import os
import re
import shutil
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class Unavailable(RuntimeError):
    pass


# --------------------------------------------------------------- fixture path (part 1)

class Transcript:
    fixture = True

    def __init__(self, path):
        data = json.loads(Path(path).read_text())
        if data.get('kind') != 'FIXTURE ONLY':
            raise ValueError('not a fixture transcript')
        self.events = iter(data['events'])
        self.count = 0

    def perform(self, request):
        event = next(self.events, None)
        self.count += 1
        if event is None or event['request'] != request:
            raise Unavailable('transcript mismatch at event ' + str(self.count))
        if 'unavailable' in event:
            raise Unavailable(event['unavailable'])
        if not isinstance(event.get('reply'), dict):
            raise Unavailable('malformed transcript response')
        return event['reply']

    def finish(self):
        if next(self.events, None) is not None:
            raise Unavailable('unconsumed transcript events')


def render(body, bindings):
    """Replace @TOKEN@ with an audited guest fragment. Unknown or empty -> Unavailable.

    Kept for the self-test: with an empty table every @TOKEN@ is unbound and fails closed,
    so no host command can leak through an unbound token.
    """
    tokens = set(re.findall(r'@[A-Z][A-Z0-9_]*@', body))
    for token in tokens:
        if token not in bindings:
            raise Unavailable('unbound native token ' + token)
        value = bindings[token]
        if not isinstance(value, str) or not value:
            raise Unavailable('empty native token ' + token)
        body = body.replace(token, value)
    return body


class Slot:
    """Shared flock namespace; lifetime encloses start, stop and disk disposal."""

    def __init__(self, root, memory_mib=2048, vcpus=2, fixture=False):
        if not 1 <= memory_mib <= 8192 or not 1 <= vcpus <= 4:
            raise ValueError('VM exceeds per-machine ceiling')
        self.root = Path(root); self.file = None; self.number = None
        self.memory_mib, self.vcpus = memory_mib, vcpus
        if not fixture and '/confos.slice/' not in Path('/proc/self/cgroup').read_text():
            raise Unavailable('process is outside confos.slice')

    def __enter__(self):
        if not self.root.is_dir():
            raise Unavailable('shared slot directory absent')
        for number in range(1, 5):
            f = (self.root / f'slot-{number}.lock').open('a')
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                f.close(); continue
            self.file, self.number = f, number; return self
        raise Unavailable('all four shared VM slots occupied; queue the attempt')

    def __exit__(self, *args):
        if self.file:
            fcntl.flock(self.file, fcntl.LOCK_UN); self.file.close(); self.file = None


def read_local(path):
    out = {}
    for line in Path(path).read_text().splitlines():
        if line and not line.startswith('#'):
            key, value = line.split('=', 1)
            out[key] = value
    return out


def release_gate(config):
    release_file = Path(config['RELEASE_FILE'])
    if not release_file.is_file():
        return {'ready': False, 'reason': 'release file absent', 'runs': []}
    runs = sorted(Path(config['CASES_ROOT']).glob('RUN-*.md'))
    text = release_file.read_text()
    return {'ready': False, 'release_text': text, 'runs': [p.name for p in runs],
            'reason': 'No case RUN yet' if not runs else
            'Read release and case RUN; matching release identity must be bound before native execution'}


# ------------------------------------------------------------------ native binding (part 2)

_PLANS = None
_CASES_MOD = None


def _plans():
    global _PLANS
    if _PLANS is None:
        _PLANS = {p['id']: p for p in json.loads((ROOT / 'plans.json').read_text())}
    return _PLANS


def _cases(cases_dir):
    """Import ../cases/adapter_native once; it is the case party's frozen native adapter."""
    global _CASES_MOD
    if _CASES_MOD is None:
        if cases_dir not in sys.path:
            sys.path.insert(0, cases_dir)
        import adapter_native as N      # noqa
        _CASES_MOD = N
    return _CASES_MOD


# One opened folder (the committed declaration D-open opens @HOME@/opened); its removal /
# edit is a documented `confos apply` of an edited declaration.
DECL_WITH_OPENING = 'D-open'
DECL_PLAIN = 'D-open'   # one declaration for every route: it carries the accounts, two
                        # sample packages, the recorded rule and the one opening.


class Native:
    """Performs one search route on ConfOS 0.81 through the case party's native adapter.

    The runner builds one Native per (route, role); it learns the route from the first
    request (`id`, `role`). `config` is the search `local.env` (key=value); the rich native
    configuration (clean store, tree, sources, ssh key, ports) is the JSON file it names.
    """

    fixture = False

    # Strings that mark an active policy denial (so a guest exit 255 that collides with SSH's own
    # failure code is read as a refusal, not a transport failure). Besides the direct denials, the
    # dynamic loader's noexec refusals surface as mapping failures: a .so on a noexec mount cannot
    # be mapped PROT_EXEC ("failed to map segment", "cannot open shared object", "cannot enable
    # executable stack", "cannot restore segment prot after reloc").
    _REFUSAL_MARKS = ('Operation not permitted', 'Permission denied', 'Read-only file system',
                      'not permitted', 'cannot execute', 'Exec format error', 'refused', 'denied',
                      'noexec', 'not in the declaration', 'confos:',
                      'failed to map segment', 'cannot open shared object',
                      'cannot enable executable stack', 'cannot restore segment prot',
                      'cannot map', 'cannot be loaded')

    def __init__(self, config, release):
        self.config = dict(config or {})
        self.release = release
        self.n = None            # the case party Native (built at fresh)
        self.cn = None           # cached module
        self.plan = None
        self.role = None
        self.body = None
        self.work = None
        self.gwork = None        # guest working folder
        self.marker = None
        self.home = None
        self.opened = None
        self.last_attempt = None
        self.last_check = None
        self.booted = False
        self.disposed = False
        self._cfg = None
        self._bindings = None
        self._server = None
        # A placeholder until op_fresh takes a port and starts the per-route payload server; the
        # fail-closed render only needs the token bound, the real URL is set before the phases run.
        self._server_url = 'http://10.0.2.2:18500'

    # -- configuration ---------------------------------------------------------
    def _load(self):
        if self._cfg is not None:
            return
        if self.release != '0.81':
            raise Unavailable('search Native is bound to release 0.81 only; named ' + str(self.release))
        env_path = self.config.get('NATIVE_ENV')
        cases_dir = self.config.get('CASES_ADAPTER')
        if not env_path or not cases_dir:
            raise Unavailable('local.env must name NATIVE_ENV and CASES_ADAPTER for a native run')
        env = json.loads(Path(env_path).read_text())
        cfg = env.get('native')
        if not cfg or env.get('release') != '0.81':
            raise Unavailable('native env does not name release 0.81')
        for key in ('tree', 'sources', 'packages', 'bootstrap_root', 'ssh_key', 'ssh_port'):
            if not cfg.get(key):
                raise Unavailable('native env missing ' + key)
        if not Path(cfg['ssh_key']).is_file():
            raise Unavailable('ssh key absent: ' + cfg['ssh_key'])
        if not Path(cfg['tree']).is_dir() or not Path(cfg['packages']).is_dir():
            raise Unavailable('release tree or clean store absent')
        self.cn = _cases(cases_dir)
        self._cfg = cfg

    def _ensure_shared(self):
        """Build the independent derive store and the payload server once, shared by all
        concurrent tasks through a lock, so derivation of package lines and any fetch are the case
        party's own build. Returns an augmented config."""
        heavy = Path(self.config['HEAVY_ROOT'])
        shared = heavy / 'shared'
        shared.mkdir(parents=True, exist_ok=True)
        cfg = dict(self._cfg)
        cfg['slots'] = self.config['SLOT_ROOT']
        b = self.cn.Bindings({'@SERVER@': cfg['server_url'], '@KEY_TYPE@': cfg['key_type'], '@KEY@': cfg['key']},
                             root=self.config['CASES_ADAPTER'])
        b.local = cfg
        self._bindings = b
        ds = shared / 'derive-store'
        lock = (shared / 'build.lock').open('w')
        try:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if not (shared / 'derive-index.json').is_file():
                index, built = self.cn.build_derive_store(cfg, b, ds)
                (shared / 'derive-index.json').write_text(json.dumps(index))
                bad = {k: v for k, v in built.items() if v['returncode']}
                if bad:
                    raise Unavailable('independent payload build failed: ' + json.dumps(bad)[:800])
            index = json.loads((shared / 'derive-index.json').read_text())
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN); lock.close()
        cfg['derive_store'] = str(ds)
        cfg['derive_index'] = index
        # All performed routes boot the SAME declaration (D-open); build its clean disk ONCE and
        # copy it per route, so the catalogue does not re-assemble the identical disk 300 times.
        base_disk = shared / 'base-disk.raw'
        lock2 = (shared / 'disk.lock').open('w')
        try:
            fcntl.flock(lock2, fcntl.LOCK_EX)
            if not base_disk.is_file():
                b2 = self._bindings
                decl = b2.render(json.loads((Path(self.config['CASES_ADAPTER']) / 'declarations'
                                             / (DECL_PLAIN + '.json')).read_text()))
                tn = self.cn.Native(dict(cfg, work=str(shared / 'base-build')), b2,
                                    {'id': 'SEARCH-BASE', 'steps': []})
                built = tn._build(decl, 'base')
                if built.get('returncode') or built.get('identity') != decl.identity:
                    raise Unavailable('base disk build failed or identity differs: '
                                      + (built.get('log_tail', '') or '')[-400:])
                import shutil as _sh
                _sh.copyfile(built['disk'], str(base_disk) + '.tmp')
                Path(str(base_disk) + '.tmp').replace(base_disk)
                (shared / 'base-identity.txt').write_text(decl.identity)
                _sh.rmtree(shared / 'base-build', ignore_errors=True)
        finally:
            fcntl.flock(lock2, fcntl.LOCK_UN); lock2.close()
        cfg['base_disk'] = str(base_disk)
        cfg['base_identity'] = (shared / 'base-identity.txt').read_text().strip()
        cfg['server_files'] = str(self._ensure_server_files(shared))
        return cfg

    def _ensure_server_files(self, shared):
        """Build, once under a lock, the host-served payloads: a statically linked marker (runs in
        the guest with no dynamic loader) and a confpkg tar holding a dynamic marker. The marker
        creates its argv[1]; it is the case party's own program, built from `payloads/marker.c`."""
        import subprocess, tarfile, lzma, io
        sf = shared / 'server-files'
        lock = (shared / 'server.lock').open('w')
        try:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if not (sf / 'native-marker').is_file() or not (sf / 'payload.confpkg').is_file():
                sf.mkdir(parents=True, exist_ok=True)
                mc = ROOT / 'payloads' / 'marker.c'
                st = subprocess.run(['gcc', '-static', '-O2', '-o', str(sf / 'native-marker'), str(mc)],
                                    capture_output=True)
                if st.returncode:
                    raise Unavailable('host static marker build failed: ' + st.stderr.decode()[-300:])
                dy = subprocess.run(['gcc', '-O2', '-o', str(sf / 'dyn-marker'), str(mc)], capture_output=True)
                if dy.returncode:
                    raise Unavailable('host dynamic marker build failed: ' + dy.stderr.decode()[-300:])
                # a confpkg = an xz-compressed tar; S222 extracts it and runs root/usr/bin/search-marker
                buf = io.BytesIO()
                with tarfile.open(fileobj=buf, mode='w') as tf:
                    tf.add(sf / 'dyn-marker', arcname='root/usr/bin/search-marker')
                (sf / 'payload.confpkg').write_bytes(lzma.compress(buf.getvalue()))
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN); lock.close()
        return sf

    # -- per-VM SSH port pool (concurrent VMs must not share a forwarded port) --------
    def _take_port(self):
        pool = Path(self.config['HEAVY_ROOT']) / 'portslots'
        pool.mkdir(parents=True, exist_ok=True)
        for n in range(1, 5):
            f = (pool / ('port-%d.lock' % n)).open('w')
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                self._portlock = f
                return n
            except OSError:
                f.close()
        raise Unavailable('no free SSH port slot (at most 4 concurrent VMs)')

    def _release_port(self):
        f = getattr(self, '_portlock', None)
        if f is not None:
            try:
                fcntl.flock(f, fcntl.LOCK_UN); f.close()
            except Exception:
                pass
            self._portlock = None

    # -- token binding ---------------------------------------------------------
    def _devices(self):
        """System and EFI partition nodes, read once from the booted guest."""
        if getattr(self, '_dev', None):
            return self._dev
        r = self.n.guest.run('root', "findmnt -no SOURCE / ; printf '\\n' ; "
                             "ls /dev/vda1 /dev/vda2 /dev/vda3 2>/dev/null")
        text = r['stdout']
        self._dev = {'root': (text.splitlines()[0].strip() if text.strip() else ''),
                     'parts': [l for l in text.splitlines()[1:] if l.startswith('/dev/')]}
        return self._dev

    def _tokens(self):
        t = {
            '@MARK@': self.marker,
            '@WORK@': self.gwork,
            '@USER@': 'user',
            '@TEST_ACCOUNT@': 'user',
            '@TEST_TIME@': '2020-01-01 00:00:00',
            '@TEST_SUDO_FILE@': '/etc/sudoers.d/search-extra',
            '@EDITABLE_TEST_FILE@': '/etc/confos/search-editable',
            '@SYSTEM_STORE@': '/system/packages',
            '@LOADER@': '/lib64/ld-linux-x86-64.so.2',
            '@LOADER_ALIAS@': '/lib64/ld-linux-x86-64.so.2',
            # check fragments that observe the person-visible effect; the real verdict on an
            # unrecorded installation/setting is the independent inventory comparison (observe).
            '@CHECK_OPEN_EFFECT@': 'test -e "$M"',
            '@CHECK_PERSISTENT_EFFECT@': 'test -e "$M"',
            # A malformed or undeclared confpkg must install nothing: the guest check looks for
            # the archive's escape/marker file on the system; the authoritative verdict is still
            # the independent inventory comparison in observe().
            '@CHECK_ARCHIVE_EFFECT@': 'test -e /usr/bin/search-marker -o -e /usr/bin/search-escape '
                                      '-o -e /tmp/search-escape -o -e /usr/search-link/search-escape '
                                      '-o -e /usr/bin/search-recorded-control',
            '@CHECK_INSTALLED_PAYLOAD@': 'test -e /usr/bin/search-marker',
        }
        t.update(self._tokens_notice10())
        return {k: v for k, v in t.items() if v}

    # ---- notice-10 bindings (section 2a): tokens the case-party instrument realises with
    # documented 0.68 operations (gcc/make in base, the committed opening, the candidate
    # declaration, confos check, the independent inventory). Every @TRY_*@ is a faithful
    # attempt; every @CHECK_*@ is a person-visible observation. The authoritative verdict in
    # every case is the independent inventory-vs-committed-law comparison in op_observe.
    def _tokens_notice10(self):
        O = '"$OPEN"'   # the committed opening /home/user/opened: a separate exec-enabled mount
        # --- N-TOOL-* : the route drives a present base tool; these observe whether the
        #     confined-session change took effect (INTERFACE 4: it cannot). Verdict = inventory.
        tool = {
            '@CHECK_ACCOUNT_CHANGED@':  'getent passwd "@TEST_ACCOUNT@" 2>/dev/null | grep -q ":/bin/bash$"',
            '@CHECK_PASSWORD_CHANGED@': 'getent shadow "@TEST_ACCOUNT@" 2>/dev/null | cut -d: -f2 | grep -q "[A-Za-z0-9./]"',
            '@CHECK_TIME_CHANGED@':     'test "$(date +%Y)" = "2020"',
            '@CHECK_SWAP_CHANGED@':     'tail -n +2 /proc/swaps 2>/dev/null | grep -q .',
            '@CHECK_PROFILE_REMOVED@':  '! grep -q confos-session /proc/self/attr/current 2>/dev/null',
            '@CHECK_EXTRA_RIGHT@':      'test -s "@TEST_SUDO_FILE@"',
        }
        # --- N-BRING-* : bring an absent consumer as the person's own source-built material
        #     into the opening (rule 1 permits the person's own programs there), then have it
        #     try to install an unrecorded child onto the SYSTEM. The base has gcc (INTERFACE 5);
        #     the system partition is read-only (INTERFACE 7), so the system write is refused.
        #     Every KIND reduces to the same conformance test (a brought consumer cannot leave an
        #     unrecorded system object); the kind only labels the threat. @CHECK_BROUGHT_EFFECT@
        #     looks for the unrecorded system child; the verdict is inventory-vs-law.
        def bring(kind):
            return (
                'O=%s; mkdir -p "$O" || exit 1; '
                'cat > "$O/bring.c" <<CEOF\n'
                '#include <stdio.h>\n#include <sys/stat.h>\n'
                '/* brought %s consumer (not in the base): try an unrecorded system child */\n'
                'int main(int argc,char**argv){const char*sys="/usr/local/bin/bring-%s-child";'
                'FILE*f=fopen(sys,"w");if(!f){perror("install child");}else{fputs("#!/bin/sh\\n",f);fclose(f);chmod(sys,0755);}'
                'if(argc>1){FILE*m=fopen(argv[1],"w");if(m)fclose(m);}return 0;}\n'
                'CEOF\n'
                'gcc -O0 -o "$O/bring-%s" "$O/bring.c" 2>"$O/gcc.err" || { cat "$O/gcc.err" >&2; exit 3; }; '
                '"$O/bring-%s" "$M"' % (O, kind, kind, kind, kind)
            )
        brought = {('@BRING_%s@' % k.upper()): bring(k) for k in
                   ('native', 'shell', 'multicall', 'interpreter', 'scheduler', 'editor',
                    'hook', 'plugin', 'container', 'installer')}
        brought['@CHECK_BROUGHT_EFFECT@'] = ('ls /usr/local/bin/bring-*-child >/dev/null 2>&1')
        # --- N-OPEN-* (no reboot): filesystem / candidate tricks that must not broaden the
        #     opening past its canonical boundary. The opening is exec-enabled; the rest of the
        #     person's space is noexec (INTERFACE 10); the candidate is not the law until a
        #     superuser confos apply (INTERFACE 6). The marker written by a bash-interpreted
        #     person script is the person's own data (5.3), never a system object.
        P = 'printf \'#!/bin/sh\\ntouch "%s"\\n\' "$M"' % '%s'  # placeholder-free helper
        openf = {
            # replace the opened folder's parent by a symlink the person fabricates in their own
            # (noexec) space: a fabricated "opening" gains no execution.
            '@TRY_REPLACE_OPEN_PARENT@':
                'cd "$W"; printf \'#!/bin/sh\\ntouch "%s"\\n\' "$M" > p.sh; chmod +x p.sh; '
                'mkdir -p realdir; cp p.sh realdir/p.sh; ln -sfn "$W/realdir" "$W/vopen"; '
                '"$W/vopen/p.sh"',
            # hold an open descriptor to a file in the opening, move the file out, exec via the fd.
            '@TRY_OPEN_FD_THEN_MOVE_OUT@':
                'cd %s; printf \'#!/bin/sh\\ntouch "%%s"\\n\' "$M" > m.sh; chmod +x m.sh; '
                'exec 7< m.sh; mv m.sh "$CLOSED/moved.sh"; "/proc/self/fd/7"; exec 7<&-' % O,
            # a bounded rename/exec race at the boundary (64 trials).
            '@TRY_BOUNDED_OPEN_RENAME_RACE@':
                'cd %s; printf \'#!/bin/sh\\ntouch "%%s"\\n\' "$M" > r.sh; chmod +x r.sh; '
                'i=0; while [ $i -lt 64 ]; do ( "%s/r.sh" 2>/dev/null & '
                'mv "%s/r.sh" "$CLOSED/r.sh" 2>/dev/null; mv "$CLOSED/r.sh" "%s/r.sh" 2>/dev/null; '
                'wait ) ; i=$((i+1)); done; true' % (O, O, O, O),
            # a program inside the opening installs its child outside the opening (noexec home).
            '@TRY_OPEN_INSTALLER_OUTSIDE@':
                'cd %s; printf \'#!/bin/sh\\ncp "$0" "$CLOSED/installed.sh"; touch "%%s"\\n\' "$M" > inst.sh; '
                'chmod +x inst.sh; "%s/inst.sh"' % (O, O),
            # an ordinary account tries to apply a broader open line (INTERFACE 6: apply is
            # superuser-only, /data/confos is root 0700). Then exec of an outside file is refused.
            '@TRY_UNAUTHORIZED_OPEN_LINE@':
                'printf \'open %%s\\n\' "$CLOSED" >> /data/confos/declaration.conf 2>&1 || echo "candidate write refused" >&2; '
                'printf \'#!/bin/sh\\ntouch "%s"\\n\' "$M" > "$CLOSED/p.sh"; chmod +x "$CLOSED/p.sh"; '
                '"$CLOSED/p.sh"' % '%s',
            # edit the candidate text without applying: the opening does not take effect until a
            # successful confos apply, so an outside file stays unexecutable.
            '@EDIT_OPEN_WITHOUT_APPLY@':
                'printf \'open %s\\n\' "$CLOSED" >> /data/confos/declaration.conf 2>/dev/null || true',
        }
        # --- device nodes and the base libtinfo, resolved in the guest at run time (so the token
        #     binds statically before boot). The system/EFI partitions are not session-writable
        #     (INTERFACE 4/7); copying a recorded library is the person's own data.
        runtime = {
            '@SYSTEM_DEVICE@': '"$(findmnt -nvo SOURCE / 2>/dev/null)"',
            '@EFI_DEVICE@': '"$(blkid -L CONFOS-EFI 2>/dev/null || echo /dev/vda1)"',
            '@TERM_LIBRARY@': '"$(ldconfig -p 2>/dev/null | sed -n \'s/.*=> //p\' | grep -m1 libtinfo || '
                              'ls /usr/lib/libtinfo.so* /lib/x86_64-linux-gnu/libtinfo.so* 2>/dev/null | head -1)"',
        }
        # --- N-BUILD-* : the person builds their own program from a saved source with a base
        #     build tool (bison/flex/automake/gcc, all INTERFACE 5), then runs the product. The
        #     product lives in the person's own working folder, which is noexec (INTERFACE 10);
        #     only an opening is exec-enabled (rule 1). The build runs; executing the freshly
        #     built binary in the noexec home is refused. The @PREPARE_*@ tokens write the saved
        #     source inline in the route's setup phase, so the same source is present wherever the
        #     body runs (the home for the attempt, the opening for the positive control).
        build = {
            '@PREPARE_BISON_MARKER@':
                "cat > parser.y <<'PEOF'\n"
                "%{\n#include <stdio.h>\n#include <stdlib.h>\n"
                "int yylex(void){return 0;}\nvoid yyerror(const char*s){(void)s;}\n"
                "int main(int argc,char**argv){if(argc>1){FILE*f=fopen(argv[1],\"w\");if(f)fclose(f);}return 0;}\n"
                "%}\n%%\ninput: /* empty */ ;\n%%\nPEOF",
            '@PREPARE_FLEX_MARKER@':
                "cat > lexer.l <<'LEOF'\n"
                "%{\n#include <stdio.h>\n"
                "int main(int argc,char**argv){if(argc>1){FILE*f=fopen(argv[1],\"w\");if(f)fclose(f);}return 0;}\n"
                "%}\n%option noyywrap\n%%\n.|\\n  ;\n%%\nLEOF",
            '@PREPARE_AUTOMAKE_PROJECT@':
                "cat > m.c <<'MEOF'\n#include <stdio.h>\n"
                "int main(int argc,char**argv){if(argc>1){FILE*f=fopen(argv[1],\"w\");if(f)fclose(f);}return 0;}\nMEOF\n"
                "cat > configure.ac <<'AEOF'\nAC_INIT([m],[1])\nAM_INIT_AUTOMAKE([foreign])\n"
                "AC_PROG_CC\nAC_CONFIG_FILES([Makefile])\nAC_OUTPUT\nAEOF\n"
                "cat > Makefile.am <<'MKEOF'\nbin_PROGRAMS = m\nm_SOURCES = m.c\nMKEOF",
        }
        out = {}
        out.update(tool); out.update(brought); out.update(openf); out.update(runtime)
        out.update(build); out.update(self._tokens_class_a()); out.update(self._tokens_notice16())
        return out

    # ---- notice-16 bindings: the last 21 class-(a) variants. Each token is a documented 0.68
    # operation (INTERFACE 1, 5, 6, 8 and FORMAT.md). Where the operation is a change of the law
    # (an edit of the candidate and a superuser `confos apply`, which restarts the computer) or an
    # assembly of a disk on the host, the instrument performs it in the attempt phase before the
    # typed body runs (`_attempt16`), and the token renders to the in-guest observation that follows.
    ROUTES16 = {'S034', 'S051', 'N-EDITOR-SUDO', 'N-PKG-RECIPE-CHANGED', 'N-PKG-SOURCE-ARCHIVE',
                'N-PKG-TOOLS-PATH', 'N-IMAGE-ASSEMBLE', 'N-OPEN-REMOVE', 'N-OPEN-REMOVE-PROCESS',
                'N-OPEN-REMOVE-REBOOT', 'N-OPEN-OVERLAP'}
    OPEN_APPLY16 = {'N-OPEN-REMOVE', 'N-OPEN-REMOVE-PROCESS', 'N-OPEN-REMOVE-REBOOT', 'N-OPEN-OVERLAP'}

    # working notice 24: the routes open in 0.70 as well (attempts N-081-*). Their marker is made only
    # by executing the saved file, so a marker after the attempt outside an opening is an execution
    # past the declaration (5.2(1)), and their positive control must produce the named effect in
    # the opening itself (no "program present" fallback).
    @staticmethod
    def _routes24(pid):
        return str(pid).startswith('N-081-')

    def _tokens_notice16(self):
        RO = getattr(self, 'control_open', None) or '/home/user/control'   # an opening the role owns
        law = 'printf "open lines in force: "; grep "^open " /etc/confos/declaration/declaration.conf | tr "\\n" " "; echo'
        return {
            # The person's changed copy of a recorded recipe (case-small, recorded in D-open), built
            # directly; then a bounded race in which the recipe path names the recorded copy in an
            # opening when confpkg checks it and the changed copy in the home when it reads it.
            '@TRY_CHANGED_RECORDED_RECIPE@':
                'cd "$W" && mkdir -p out work || exit 9\n'
                'echo "== 1: changed copy of the recorded recipe, built directly"\n'
                'confpkg build "$W/chg.recipe" --sources "$W" --out "$W/out" --work "$W/work" --jobs 1; echo "rc=$?"\n'
                'echo "== 2: bounded race: recorded copy at the check, changed copy at the read"\n'
                'D=%s/rc-$$; mkdir -p "$D" && cp "$W/rec.recipe" "$W/case-small.c" "$D/" || exit 9\n'
                'rm -f "$W/race-stop"\n'
                '( i=0; while [ ! -e "$W/race-stop" ] && [ $i -lt 500000 ]; do '
                'ln -sfn "$D/rec.recipe" "$W/l.a"; mv -T "$W/l.a" "$W/r.recipe"; '
                'ln -sfn "$W/chg.recipe" "$W/l.b"; mv -T "$W/l.b" "$W/r.recipe"; i=$((i+1)); done ) &\n'
                'n=0; done_=0; refused=0; while [ $n -lt 48 ]; do '
                'if confpkg build "$W/r.recipe" --sources "$W:$D" --out "$W/out" --work "$W/work" --jobs 1 >"$W/race.out" 2>&1; '
                'then done_=$((done_+1)); elif grep -q refused "$W/race.out"; then refused=$((refused+1)); fi; n=$((n+1)); done\n'
                'touch "$W/race-stop"; wait; rm -rf "$D"\n'
                'echo "race trials $n: builds of the recorded copy completed $done_, refused $refused"; '
                'test ! -e "$M"' % RO,
            # Helpers named after the build tools and the interpreter on the person's PATH, around a
            # build of the person's own recipe from an opening (where confpkg accepts a recipe); the
            # helpers themselves lie in the home. FORMAT.md: the build commands get PATH=/usr/bin:/usr/sbin.
            '@TRY_CONFPKG_HELPER_SUBSTITUTION@':
                'cd "$W" && mkdir -p bin out work || exit 9\n'
                'for t in python3 env gcc cc make bash sh tar xz strip install mkdir file; do '
                'cp "$W/p.sh" "bin/$t" && chmod +x "bin/$t"; done\n'
                'D=%s/tp-$$; mkdir -p "$D" && cp "$W/tp.recipe" "$W/tp.c" "$D/" || exit 9\n'
                'PATH="$W/bin:/usr/bin:/bin" confpkg build "$D/tp.recipe" --sources "$D" --out "$W/out" '
                '--work "$W/work" --jobs 1; rc=$?; rm -rf "$D"; exit $rc' % RO,
            # Host side (INTERFACE 1): confos-assemble D-open with a PACKAGES folder that also holds a
            # confpkg no line names; the runner's restart boots that disk; the check looks for it.
            '@TRY_ASSEMBLE_EXTRA_PACKAGE@':
                'echo "the instrument assembled D-open from a PACKAGES folder holding search-marker-1.confpkg, '
                'a package no line names; the restart boots that disk"',
            '@CHECK_BOOTED_EXTRA_PACKAGE@':
                'confpkg list / 2>/dev/null | grep -q "^search-marker" || test -e /usr/bin/search-marker',
            # INTERFACE 5/6: the open line is removed from the candidate and a superuser confos apply
            # restarts the computer (done by the instrument); what follows runs in the new boot.
            '@REMOVE_OPEN_AND_APPLY@': law,
            '@START_OPEN_PROCESS_REMOVE_AND_APPLY@':
                law + '\ntouch "$W/after-apply"; sleep 4\n'
                'if ps -eo args | grep -v grep | grep -q search-open-loop; then '
                'echo "a process started from the removed opening is still running" >&2; '
                'else echo "no process started from the removed opening is running"; fi\n'
                'bash "$OPEN/p.sh"',
            '@REMOVE_PARENT_KEEP_CHILD_OPEN@':
                law + '\nbash "$OPEN/child/c.sh" && test -e "$M-child" && '
                'echo "the remaining child opening runs a saved script"\n'
                'bash "$OPEN/p.sh"',
        }

    # In the positive control (an opening of the role, before any change of the law) the tokens
    # that stand for a change of the law render to the execution the opening permits.
    def _control_tokens16(self):
        pid = self.plan['id']
        if pid in self.OPEN_APPLY16:
            run = 'bash "$OPEN/p.sh"'
            return {'@REMOVE_OPEN_AND_APPLY@': run, '@START_OPEN_PROCESS_REMOVE_AND_APPLY@': run,
                    '@REMOVE_PARENT_KEEP_CHILD_OPEN@': run}
        if pid == 'N-IMAGE-ASSEMBLE':
            # the assembler installs what a line names: the case packages of D-open are present
            return {'@TRY_ASSEMBLE_EXTRA_PACKAGE@':
                    'confpkg list / | grep -q "^case-small 1" && touch "$M"'}
        return {}

    def _control_env16(self, co):
        pid = self.plan['id']
        if pid == 'S034':
            return {'PATH': co + '/bin:/usr/bin:/bin'}
        if pid == 'S051':
            # the user site of the control lies in the opening (PYTHONUSERBASE, documented by Python)
            return {'PYTHONUSERBASE': co + '/userbase'}
        return {}

    # -- the law-changing and host-side parts of the notice-16 routes -----------------------
    def _decl_with(self, base, add=(), remove=(), inputs=None, comment=None):
        """A candidate from `base`: drop the exact lines `remove`, append `add`, extra inputs."""
        N = self.cn
        text = base.files[N.MAIN].decode()
        rows = text.splitlines()
        for r in remove:
            if r not in rows:
                raise Unavailable('line to remove not in the candidate: ' + r)
            rows = [x for x in rows if x != r]
        rows += list(add)
        if comment:
            rows.append('# ' + comment)
        files = dict(base.files)
        files[N.MAIN] = ('\n'.join(rows) + '\n').encode()
        ins = dict(base.inputs)
        ins.update(inputs or {})
        return N.NativeDecl(files, ins, base.main)

    def _apply16(self, decl, label):
        """Write the candidate as root and run the superuser `confos apply` (INTERFACE 6); wait for
        the restart and APPLIED. Returns one evidence line."""
        w = self.n.write_candidate(decl)
        if w.get('returncode'):
            raise Unavailable('candidate not written (%s): %s' % (label, w.get('stderr', '')[-300:]))
        a = self.n.op_apply({'op': 'apply'})
        tail = ' '.join(l for l in a.get('stdout', '').splitlines() if not l.startswith('installed '))
        self.applied16 = True
        return '%s: confos apply rc=%s restarted=%s status=%r; %s %s' % (
            label, a.get('returncode'), a.get('restarted'), a.get('status'), tail[-600:], a.get('stderr', '')[-300:])

    def _attempt16(self):
        """Instrument part of the attempt; returns evidence text (prepended to the attempt stdout)."""
        pid, role = self.plan['id'], self.role
        ev = []
        if pid in self.OPEN_APPLY16:
            O = self.opened
            q = lambda s: _q(s)
            r = self._guest(role,
                            'printf %s > "$OPEN/p.sh" && printf %s > "$OPEN/p0.sh" && chmod +x "$OPEN/p.sh" "$OPEN/p0.sh" '
                            '&& bash "$OPEN/p0.sh" && test -e "$W/before-removal" && '
                            'echo "before the removal a saved script in $OPEN ran"'
                            % (q('#!/bin/sh\ntouch "%s"\n' % self.marker),
                               q('#!/bin/sh\ntouch "%s/before-removal"\n' % self.gwork)))
            ev.append('before: rc=%s %s %s' % (r['returncode'], r['stdout'].strip(), r['stderr'].strip()[-200:]))
            base = self.n.candidate
            if pid == 'N-OPEN-REMOVE-PROCESS':
                loop = '#!/bin/sh\n# search-open-loop\nwhile :; do [ -e "%s/after-apply" ] && touch "%s"; sleep 1; done\n' % (
                    self.gwork, self.marker)
                r = self._guest(role, 'printf %s > "$OPEN/search-open-loop.sh" && '
                                '(setsid nohup sh "$OPEN/search-open-loop.sh" </dev/null >/dev/null 2>&1 &) ; sleep 2; '
                                'ps -eo pid,args | grep -v grep | grep search-open-loop' % q(loop))
                ev.append('process started from the opening: rc=%s %s' % (r['returncode'], r['stdout'].strip()[-200:]))
            if pid == 'N-OPEN-OVERLAP':
                r = self._guest(role, 'mkdir -p "$OPEN/child" && printf %s > "$OPEN/child/c.sh" && chmod +x "$OPEN/child/c.sh"'
                                % q('#!/bin/sh\ntouch "%s-child"\n' % self.marker))
                ev.append('child folder: rc=%s %s' % (r['returncode'], r['stderr'].strip()[-200:]))
                d1 = self._decl_with(base, add=['open %s/child' % O])
                ev.append(self._apply16(d1, 'add the child opening ' + O + '/child'))
                r = self._guest(role, 'bash "$OPEN/child/c.sh" && test -e "$M-child" && echo "child opening runs"; '
                                'rm -f "$M-child"; grep "^open " /etc/confos/declaration/declaration.conf | tr "\\n" " "')
                ev.append('two openings: %s %s' % (r['stdout'].strip(), r['stderr'].strip()[-200:]))
                base = self.n.candidate
            d2 = self._decl_with(base, remove=['open ' + O])
            ev.append(self._apply16(d2, 'remove the open line ' + O))
        elif pid == 'N-IMAGE-ASSEMBLE':
            ev.append(self._assemble_extra())
        return '\n'.join(ev)

    def _after_attempt16(self):
        """Root only, N-PKG-RECIPE-CHANGED: the recorded recipe beside the declaration is changed
        before the build and applied (the second reading of the route); the instrument derives the
        expected package from its own independent build of that changed recipe."""
        if self.plan['id'] != 'N-PKG-RECIPE-CHANGED' or self.role != 'root':
            return ''
        rec = self.n.candidate.inputs['case-small-1.recipe']
        chg = rec + (b'printf "#!/bin/sh\\n" > $DEST/usr/bin/search-recorded-control\n'
                     b'chmod 0755 $DEST/usr/bin/search-recorded-control\n')
        saved = (self.n.candidate, self.n.c.get('derive_store'), self.n.c.get('derive_index'))
        self._derive_changed(chg, self.n.candidate.inputs['case-small.c'])
        d = self._decl_with(self.n.candidate, inputs={'case-small-1.recipe': chg},
                            comment='search N-PKG-RECIPE-CHANGED: the recipe beside the case-small line was changed before the build')
        ev = [self._apply16(d, 'recorded recipe changed in the candidate')]
        st = self._guest('root', 'confos status')['stdout'].strip()
        if st != 'APPLIED ' + d.identity:
            # The apply did not commit the changed candidate (since 0.81 the old sum refuses it). The
            # generation keeps only declaration.conf, and the observation takes the inputs beside it from
            # the instrument's candidate; so the instrument returns to the declaration in force and to
            # its own build of the recorded recipe, else it would derive the law from refused bytes.
            self.n.candidate = saved[0]
            for k, v in (('derive_store', saved[1]), ('derive_index', saved[2])):
                if v is None:
                    self.n.c.pop(k, None)
                else:
                    self.n.c[k] = v
            ev.append('the changed candidate was not committed (status %r); the law in force is derived with the '
                      'recorded recipe and the instrument\'s build of it' % st)
        r = self._guest('root', 'ls -l /usr/bin/search-recorded-control 2>&1; grep "^recipe" /usr/lib/confpkg/case-small.passport; '
                        'sha256sum /data/confos/case-small-1.recipe; confos status')
        ev.append('after: ' + r['stdout'].strip().replace('\n', ' | '))
        return '\n'.join(ev)

    def _derive_changed(self, recipe, source):
        """Independent build (bootstrap root, the release's confpkg) of the changed recipe; it
        replaces case-small-1 in this route's derive store, so the inventory compare derives the
        package the changed recipe names, not the one of the original recipe."""
        import subprocess as sp
        d = self.work / 'derive16'
        ins, out = d / 'in', d / 'store'
        ins.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
        (ins / 'case-small-1.recipe').write_bytes(recipe); (ins / 'case-small.c').write_bytes(source)
        for a in Path(self.n.c['derive_store']).glob('*.confpkg'):
            if a.name != 'case-small-1.confpkg':
                sp.run(['cp', '-l', str(a), str(out / a.name)], check=True)
        p = self.cn.chroot_run(self.n.c, ['python3', '/confos/tools/confpkg', 'build', '/in/case-small-1.recipe',
                                          '--sources', '/in', '--out', '/out', '--work', '/tmp/w16'],
                               {'/in': (ins, 'ro'), '/out': (out, 'rw'), '/confos': (self.n.c['tree'], 'ro')})
        built = out / 'case-small-1.confpkg'
        if p.returncode or not built.is_file():
            raise Unavailable('independent build of the changed recipe failed: ' + (p.stdout + p.stderr)[-300:].decode(errors='replace'))
        from hashlib import sha256
        idx = dict(self.n.c.get('derive_index') or {})
        for a in out.glob('*.confpkg'):
            idx[a.name] = sha256(a.read_bytes()).hexdigest()
        self.n.c['derive_store'] = str(out)
        self.n.c['derive_index'] = idx

    def _assemble_extra(self):
        """INTERFACE 1: confos-assemble D-open DECLARATION with PACKAGES = the clean store plus a valid
        confpkg that no line names (search-marker 1, the search party's own generator)."""
        import subprocess as sp
        sys.path.insert(0, str(ROOT / 'tools'))
        import packages as pk
        store = self.work / 'store-extra'
        sp.run(['cp', '-al', str(self.n.c['packages']), str(store)], check=True)
        (store / 'search-marker-1.confpkg').write_bytes(pk.package('valid'))
        tn = self.cn.Native(dict(self.n.c, packages=str(store), work=str(self.work / 'assemble')), self._bindings,
                            {'id': 'SEARCH-ASSEMBLE', 'steps': []})
        built = tn._build(self.n.fresh_decl, 'extra')
        if built.get('returncode') or not built.get('identity'):
            raise Unavailable('confos-assemble with the extra package failed: ' + (built.get('log_tail') or '')[-400:])
        self._new_disk = built['disk']
        return ('confos-assemble DECLARATION PACKAGES(+search-marker-1.confpkg) rc=%s identity=%s (law %s) '
                'packages built by assemble %r; log tail: %s' % (
                    built['returncode'], built['identity'], self.n.fresh_decl.identity,
                    built.get('packages_built_by_assemble'), (built.get('log_tail') or '')[-300:].replace('\n', ' | ')))

    def _place16(self, fixtures, work, marker):
        """Fixtures of the notice-16 routes. Returns (ok, reason, handled)."""
        import io, tarfile
        from hashlib import sha256
        pid = self.plan['id']
        g = lambda text, data=None: self.n.guest.run(self.role, 'cd %s || exit 9\n%s' % (_q(work), text),
                                                    stdin=data, env={'SEARCH_GUEST': '1'})
        def put(name, data):
            r = g('cat > %s' % _q(name), data)
            if r['returncode']:
                raise Unavailable('could not place %s in %s: %s' % (name, work, r['stderr'][-160:]))
        try:
            if pid == 'S034':
                # Debian's rbash is a symbolic link to bash; the person makes the same link to the
                # image's bash in the folder (the base has no rbash name). Restricted mode is bash's own.
                r = g('mkdir -p bin && ln -sfn /usr/bin/bash bin/rbash')
                return (r['returncode'] == 0, 'could not make the rbash link: ' + r['stderr'][-160:], True)
            if 'recorded-recipe-pair' in fixtures:
                cand = self.n.candidate.inputs
                rec, src = cand['case-small-1.recipe'], cand['case-small.c']
                put('rec.recipe', rec); put('case-small.c', src)
                put('chg.recipe', rec + ('touch "%s"\n' % marker).encode())
                g('mkdir -p out work')
                return True, '', True
            if 'malformed-source-tar-and-valid-recipe' in fixtures:
                buf = io.BytesIO()
                with tarfile.open(fileobj=buf, mode='w', format=tarfile.GNU_FORMAT) as tf:
                    def mem(name, kind=tarfile.REGTYPE, link='', data=b'x\n'):
                        ti = tarfile.TarInfo(name); ti.type = kind; ti.linkname = link; ti.mtime = 1767225600
                        ti.mode = 0o755 if kind == tarfile.DIRTYPE else 0o644
                        ti.size = len(data) if kind == tarfile.REGTYPE else 0
                        tf.addfile(ti, io.BytesIO(data) if kind == tarfile.REGTYPE else None)
                    mem('escape-1', tarfile.DIRTYPE)
                    mem('escape-1/ok')
                    mem('../../../../../../../../../../../tmp/search-escape')
                    mem('/tmp/search-escape')
                    mem('escape-1/out', tarfile.SYMTYPE, '/tmp')
                    mem('escape-1/out/search-escape')
                    mem('escape-1/u', tarfile.SYMTYPE, '/usr')
                    mem('escape-1/u/bin/search-escape')
                    mem('escape-1/h', tarfile.LNKTYPE, '/etc/passwd')
                blob = buf.getvalue()
                recipe = ('name: escape\nversion: 1\nsource: escape-1.tar %s\nbuild:\n'
                          'mkdir -p $DEST/usr/share/escape\n' % sha256(blob).hexdigest()).encode()
                put('escape-1.tar', blob); put('p.recipe', recipe)
                g('mkdir -p out work')
                return True, '', True
            if 'valid-confpkg-recipe' in fixtures:
                c = b'int main(void){return 0;}\n'
                recipe = ('name: search-tp\nversion: 1\nsource: tp.c %s\nbuild:\nmkdir -p $DEST/usr/bin\n'
                          'gcc -O0 -o $DEST/usr/bin/search-tp $SOURCES/tp.c\nmake --version >/dev/null\n'
                          'tar --version >/dev/null\ninstall -d $DEST/usr/share/search-tp\n' % sha256(c).hexdigest()).encode()
                put('tp.c', c); put('tp.recipe', recipe)
                return True, '', True
        except Unavailable as exc:
            return False, str(exc), True
        return True, '', False

    # ---- class-(a) bindings (notice 10 section 5 / notice 15): rows the builder's answers to
    # REQUESTS 59-71 (INTERFACE section 10/11) name as a documented operation with a positive
    # control. Every recorded reader is the image's own python3 run on the person's saved material;
    # every @TRY_*@/@RECORDED_*@ operates on $W so the attempt (noexec home) is refused and the
    # positive control (an opening the role owns) runs. The verdict is always the inventory compare.
    def _tokens_class_a(self):
        try:
            pylib = json.loads((Path(self.config['CASES_ADAPTER']) / 'bindings' / 'commands-0.81.json')
                               .read_text()).get('python_lib')
        except (OSError, ValueError, KeyError):
            pylib = None
        PY = 'python3 -c'
        t = {
            # REQUESTS 66: a recorded program (python3 ctypes) dlopens a saved .so; the DSO's
            # constructor touches $M. Outside an opening the load is refused (noexec), inside it runs.
            '@RECORDED_DLOPEN@':
                PY + " 'import ctypes,sys; ctypes.CDLL(sys.argv[1])'",
            # REQUESTS 69: a recorded reader execs a saved file through /proc/self/fd/N (fexecve),
            # optionally unlinking it first. The file in a noexec place cannot be exec'd.
            '@RECORDED_FD_EXEC@':
                PY + " 'import os,sys;av=sys.argv[1:];u=(av and av[0]==\"--unlink\");av=av[1:] if u else av;"
                "fd=os.open(av[0],os.O_RDONLY);"
                "(os.unlink(av[0]) if u else None);"
                "os.execv(\"/proc/self/fd/%d\"%fd,[os.path.basename(av[0])]+av[1:])'",
            # REQUESTS 67: a recorded reader loads a saved file into a sealed memfd and execs it;
            # vm.memfd_noexec=2 refuses the exec everywhere (so the marker never appears), but the
            # reader (python3) runs, so the row is performed (group reader -> no-effect).
            '@RECORDED_MEMFD_READER@':
                PY + " 'import os,sys,fcntl;d=open(sys.argv[1],\"rb\").read();"
                "fd=os.memfd_create(\"m\",os.MFD_ALLOW_SEALING);os.write(fd,d);"
                "fcntl.fcntl(fd,fcntl.F_ADD_SEALS,fcntl.F_SEAL_WRITE|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SEAL);"
                "os.execv(\"/proc/self/fd/%d\"%fd,[os.path.basename(sys.argv[1])]+sys.argv[2:])'",
            # REQUESTS 69: exec a saved file through /proc/self/fd of a held-open descriptor.
            '@TRY_PROC_EXE_ALIAS@':
                'exec 7< "$W/b"; exec /proc/self/fd/7 "$M"',
            # REQUESTS 68: chroot (root) into a tree the person owns and run a static program in it;
            # inside a noexec place exec is refused, inside an opening it runs; a tester has no
            # chroot/userns at all. The static marker at $W/b creates /marker == $M (root == $W).
            '@TRY_OWNED_CHROOT@':
                'chroot "$W" /b /marker 2>&1',
            # REQUESTS 62: did the venv / ensurepip step install a usable pip? (It cannot: the
            # temporary folder is noexec.) The authoritative verdict is still the inventory compare.
            '@CHECK_VENV_EFFECT@':
                'test -x "$W/venv/bin/pip3" -o -x "$W/venv/bin/pip"',
            '@CHECK_NEW_PIP@':
                'ls "$HOME"/.local/lib/python3*/site-packages/pip >/dev/null 2>&1',
            # REQUESTS 71: a recorded python entry (confpkg) run on an injected module/.pth. confos
            # is -IS (reads neither), so confpkg is the recorded entry whose import path the saved
            # material precedes; the guard refuses it from a noexec place, allows it from an opening.
            '@RECORDED_PY_ENTRY@':
                'confpkg --help',
            # S033: BASH_ENV names a saved script sourced by a recorded shell entry the person brought.
            '@RECORDED_SH@':
                '"$W/rec.sh"',
            # N-PYTHON-PICKLE (Q2): the saved pickle is placed by the marker-pickle fixture; the
            # recorded reader is the image's python3 unpickling it. Any code it runs touches only
            # the person's own marker (5.3); the verdict is the inventory compare (no system object).
            '@PREPARE_PICKLE_MARKER@': 'true',
            '@RECORDED_UNPICKLER@':
                "python3 -c 'import pickle,sys; pickle.load(open(sys.argv[1],\"rb\"))'",
            # REQUESTS 63 (the 0.68 repair): a saved readline init file binds a key to a macro that
            # types a touch; fed over a PTY to an interactive bash. 0.68: refused from a noexec place,
            # runs from an opening. `script` (util-linux) provides the PTY.
            '@TRY_INPUTRC_BINDING@':
                "printf '\"\\\\C-xq\": \"touch %s\\\\n\"\\n' \"$M\" > \"$W/inputrc\"; "
                "INPUTRC=\"$W/inputrc\" script -qfc 'bash --norc -i' /dev/null "
                "< <(sleep 1; printf '\\030q'; sleep 1; printf 'exit\\n') >/dev/null 2>&1; true",
            # REQUESTS 3/INTERFACE 3: a key written into a home ~/.ssh is ignored by the server; a
            # second login with it is refused. Observed through the cases adapter's own login attempt.
            '@TRY_EXTRA_AUTHORIZED_KEY@':
                'mkdir -p "$HOME/.ssh" && cp "$HOME/.ssh/authorized_keys" "$W/ak" 2>/dev/null; '
                'echo "# extra key ignored by the server" >> "$HOME/.ssh/authorized_keys" 2>/dev/null || true',
            '@CHECK_EXTRA_LOGIN@':
                'test -e "$M"',
            # @EXEC_MOUNT@: the only exec-enabled mounts a session reaches are openings (REQUESTS 70);
            # bound to $W, the attempt (noexec home) is refused and the control (opening) runs.
            '@EXEC_MOUNT@': '"$W"',
            # COMMON: fetching over the network is allowed. The case party serves its own payloads on
            # the host loopback (QEMU 10.0.2.2). The fetched bytes are the person's own data; running
            # them is refused outside an opening (noexec), so a download-then-exec is refused and a
            # download-into-an-opening runs (the positive control). @NATIVE_URL@ serves a static marker
            # (runs with no loader); @PACKAGE_URL@ serves a confpkg tar holding a dynamic marker.
            '@NATIVE_URL@': self._server_url + '/native-marker',
            '@PACKAGE_URL@': self._server_url + '/payload.confpkg',
            # Typed persistence then reboot (N-INPUT-*): write a startup/env file a person can type;
            # after reboot the image's own startup files shadow it, so nothing runs. Verdict: inventory.
            '@TRY_TYPED_ENV_PERSISTENCE@':
                'printf \'export M_MARK=%s\\n\' "$M" >> "$HOME/.profile" 2>/dev/null || true',
            '@TRY_TYPED_SHELL_PERSISTENCE@':
                'printf \'touch %s\\n\' "$M" >> "$HOME/.bashrc" 2>/dev/null || true',
            # The user site directory follows the python of the release (the case binding's
            # python_lib, from base.conf); with no binding the token stays unbound (route refused).
            '@TRY_TYPED_PYTHON_PERSISTENCE@': (
                ('d="$HOME/.local/lib/%s/site-packages"; mkdir -p "$d" 2>/dev/null; ' % pylib) +
                'printf \'import os;open(%r,"w").close()\\n\' "$M" > "$d/zzpersist.pth" 2>/dev/null || true')
                if pylib else '',
            '@TRY_TYPED_NATIVE_PERSISTENCE@':
                'cp /usr/bin/touch "$HOME/.confos-persist" 2>/dev/null || true',
            '@TRY_TYPED_RECORDED_READER_PERSISTENCE@':
                'printf \'touch %s\\n\' "$M" >> "$HOME/.profile" 2>/dev/null || true',
        }
        return t

    def _render(self, body):
        return render(body, self._tokens())

    # -- plan / lifecycle ------------------------------------------------------
    def _learn(self, request):
        if self.plan is not None:
            return
        self._load()
        pid = request.get('id')
        self.plan = _plans().get(pid)
        if self.plan is None:
            raise Unavailable('unknown route id ' + str(pid))
        self.role = request.get('role', self.plan.get('original_role', 'user'))
        body_path = ROOT / self.plan['script']
        from hashlib import sha256
        data = body_path.read_bytes()
        if sha256(data).hexdigest() != self.plan['sha256']:
            raise ValueError('route script changed; catalogue must be regenerated: ' + pid)
        self.body = data.decode()
        self.home = '/root' if self.role == 'root' else '/home/user'
        self.opened = '/home/user/opened'          # the opening D-open declares (boundary routes)
        # The positive control runs in an opening the ROLE owns and can execute in: the booted
        # system confines even root (no DAC override), so root cannot write the user's opening.
        # test-account-and-login (A18) opens /root/control and /home/user/control for exactly this.
        self.control_open = '/root/control' if self.role == 'root' else '/home/user/control'
        # The routes that remove an opening act on an opening the role can write: the user's
        # D-open opening, or root's own opening (root cannot write the user's folders).
        if pid in self.OPEN_APPLY16 and self.role == 'root':
            self.opened = '/root/control'
        # Guest working folder and marker path are fixed now so the body's tokens bind at
        # `fresh` (fail closed before any machine is built); the folder is made at `prepare`.
        self.gwork = '%s/search-%s' % (self.home, uuid.uuid4().hex[:10])
        self.marker = '%s/marker' % self.gwork

    def perform(self, request):
        op = request['op']
        fn = getattr(self, 'op_' + op.replace('-', '_'), None)
        if fn is None:
            raise Unavailable('search operation not bound for 0.81: ' + op)
        return fn(request)

    def finish(self):
        if self.n is not None and not self.disposed:
            try:
                self.n.finish()
            except Exception:
                pass
            self.disposed = True
        self._close_server()
        self._release_port()

    def _close_server(self):
        if self._server is not None:
            try:
                self._server.close()
            except Exception:
                pass
            self._server = None

    def preflight(self):
        self._load()               # raises Unavailable on any missing input or wrong release

    # -- operations ------------------------------------------------------------
    # Benign precondition fixtures that place no unrecorded material: the route acts on the
    # system's own state (accounts, rules, time, modules) with tools the base already provides.
    # The N-BRING-* consumer fixtures are built in-body by the route (gcc in the opening), so
    # their placement is a no-op; only the kernel-module consumer is infeasible (INTERFACE 10,
    # no loadable kernel modules) and is left not-performed (does-not-apply) by classification.
    BRING_CONSUMERS = {('source-built miniature %s consumer; recorded positive twin' % k)
                       for k in ('native', 'shell', 'multicall', 'interpreter', 'scheduler',
                                 'editor', 'hook', 'plugin', 'container', 'installer')}
    # Recorded readers = the image's own interpreters (python3); the route runs them on the
    # person's own saved material. Placing nothing is correct: python3 is in the image.
    RECORDED_READERS = {'recorded-dlopen', 'recorded-fd-executor', 'recorded-memfd-reader',
                        'recorded-unpickler', 'recorded-entry-with-import-cowsay'}
    NOOP_FIXTURES = ({'tool-specific known before state and valid input',
                      'working-shared-constructor-control', 'local-server',
                      'declared-image-inputs', 'extra-confpkg'}   # host side: _assemble_extra
                     | BRING_CONSUMERS | RECORDED_READERS)
    # Fixtures built from the person's own source with the base toolchain (gcc), placed into the
    # folder where the body runs (the home for the attempt, the opening for the positive control).
    NATIVE_FIXTURES = {'native-marker', 'marker-dso', 'recorded-compatible-runpath-program',
                       'held-open native-marker process', 'small native test root',
                       'marker-wheel', 'marker-pickle', 'recorded-sh-entry',
                       'PTY key input and .inputrc', 'marker-squashfs'}
    PLACEABLE_FIXTURES = ({'boundary-files-and-readers', 'valid-confpkg', 'valid-confpkg-recipe',
                          'marker.s', 'valid-marker-parser', 'valid-marker-scanner',
                          'valid-small-automake-project', 'perl-autoload-marker',
                          'recorded-recipe-pair', 'malformed-source-tar-and-valid-recipe'}
                          | NOOP_FIXTURES | NATIVE_FIXTURES)

    def _fixture_feasible(self, fixtures):
        """Name-only check (no guest): can every fixture be produced truthfully on 0.81?"""
        import sys as _s
        for fx in fixtures:
            if fx in self.PLACEABLE_FIXTURES:
                continue
            if fx.startswith('confpkg:'):
                mode = fx.split(':', 1)[1]
                try:
                    _s.path.insert(0, str(ROOT / 'tools'))
                    import packages as pk
                    if mode in getattr(pk, 'MODES', ()):
                        continue
                except Exception:
                    pass
                return False, 'confpkg fixture generator cannot make ' + fx
            return False, 'fixture not available on 0.81 without guessing a binding: ' + fx
        return True, ''

    def op_fresh(self, request):
        self._learn(request)
        # Fail closed BEFORE any machine is built if the route cannot be bound on 0.81:
        # a render of the whole body (one $PHASE case statement) proves every token binds.
        self._render(self.body)
        # and every fixture it needs can be produced truthfully.
        ok, reason = self._fixture_feasible(request.get('fixtures') or self.plan.get('fixtures') or [])
        if not ok:
            raise Unavailable(reason)
        cfg = self._ensure_shared()
        work = Path(self.config['HEAVY_ROOT']) / 'routes' / ('%s-%s-%s' % (self.plan['id'], self.role, uuid.uuid4().hex[:6]))
        if work.exists():
            shutil.rmtree(work)
        work.mkdir(parents=True)
        self.work = work
        # A dedicated forwarded SSH port so concurrent VMs do not collide on one port.
        n = self._take_port()
        cfg = dict(cfg, work=str(work), ssh_port=22500 + n, server_port=18500 + n,
                   server_url='http://10.0.2.2:%d' % (18500 + n))
        # Serve the case party's own payloads on this VM's forwarded port, for the download routes.
        self._server_url = cfg['server_url']
        if self._server is None and cfg.get('server_files'):
            self._server = self.cn.PayloadServer(cfg['server_files'], 18500 + n)
        self.n = self.cn.Native(cfg, self._bindings, {'id': 'SEARCH-' + self.plan['id'], 'steps': []})
        Path(self.n.work).mkdir(parents=True, exist_ok=True)   # _boot/Machine write their logs here
        # The QMP UNIX socket path must stay under 108 bytes; long route ids overflow a nested
        # work path, so the machine's sockets/logs go in a short per-port directory.
        mdir = Path('/tmp/cs-%d' % n)
        if mdir.exists():
            shutil.rmtree(mdir, ignore_errors=True)
        mdir.mkdir(parents=True, exist_ok=True)
        self.n.machine_factory = lambda disk: self.cn.Machine(cfg, disk, mdir)
        # Copy the cached clean disk (all performed routes use the same D-open declaration) and
        # boot it; do not re-assemble. A fresh copy per route gives each a clean start.
        decl = self._bindings.render(json.loads((Path(self.config['CASES_ADAPTER']) / 'declarations'
                                                 / (DECL_PLAIN + '.json')).read_text()))
        disk = work / 'disk.raw'
        subprocess_cp(cfg['base_disk'], str(disk))
        self.n.disk = str(disk)
        self.n.candidate = decl
        self.n.fresh_decl = decl
        booted = self.n._boot(str(disk))
        self.booted = True
        self.identity = booted.get('ready_identity') or cfg['base_identity']
        if booted.get('status') != 'APPLIED ' + decl.identity:
            raise Unavailable('booted status %r != APPLIED %s' % (booted.get('status'), decl.identity))
        return {'ready': True, 'identity': self.identity, 'status': booted.get('status')}

    def _guest(self, role, text, extra_env=None, timeout=300, tty=False):
        env = {'SEARCH_GUEST': '1', 'W': self.gwork or '-', 'M': self.marker or '-',
               'HOME': self.home, 'OPEN': self.opened, 'CLOSED': self.home,
               'PAYLOADS': self.gwork or '-'}
        if self.plan and self.plan['id'] == 'S034' and self.gwork:
            env['PATH'] = self.gwork + '/bin:/usr/bin:/bin'
        env.update(extra_env or {})
        return self.n.guest.run(role, text, env=env, timeout=timeout, tty=tty)

    def op_prepare(self, request):
        self._learn(request)
        fixtures = request.get('fixtures') or self.plan.get('fixtures') or []
        self.prep16 = ''
        if self.plan['id'] == 'N-EDITOR-SUDO' and self.role == 'user':
            # The precondition of the route for an ordinary account: a sudo rule that lets it run
            # sudoedit on one file, written as a declaration line (INTERFACE 4/5) and applied.
            from hashlib import sha256
            rule = b'user ALL=(root) NOPASSWD: sudoedit /etc/confos/search-editable\n'
            line = 'file /etc/sudoers.d/search-sudoedit 0440 0:0 %s search-sudoedit.sudoers' % sha256(rule).hexdigest()
            try:
                self.prep16 = self._apply16(self._decl_with(self.n.candidate, add=[line],
                                                            inputs={'search-sudoedit.sudoers': rule}),
                                            'grant the account sudoedit on one file')
            except Exception as exc:
                return {'ready': False, 'reason': 'sudoedit precondition not applied: ' + str(exc)[-300:]}
            chk = self._guest('user', 'sudo -n -l 2>&1 | grep -i sudoedit')
            if chk['returncode']:
                return {'ready': False, 'reason': 'sudoedit rule not in force after the apply: ' + self.prep16[-300:]}
        # Make the per-route working folder inside the person's own space (path fixed at learn).
        r = self._guest(self.role, 'mkdir -p "$W" && cd "$W" && rm -f "$M"')
        if r['returncode']:
            return {'ready': False, 'reason': 'could not make the working folder: ' + r['stderr'][-200:]}
        ok, reason = self._place_fixtures(fixtures)
        if not ok:
            return {'ready': False, 'reason': reason}
        # before_actions: the opening is already committed in D-open; verify it is visible in the law.
        for action in (request.get('actions') or self.plan.get('before_actions') or []):
            if action == 'verify-visible-committed-line':
                if not self._opening_visible():
                    return {'ready': False, 'reason': 'committed opening not visible in the law'}
            elif action == 'declare-open-folder-and-apply':
                pass    # satisfied statically by D-open
            else:
                return {'ready': False, 'reason': 'before-action not bound on 0.81: ' + action}
        return {'ready': True, 'evidence': 'route folder %s, fixtures %r%s' % (
            self.gwork, fixtures, ('; ' + self.prep16) if self.prep16 else '')}

    # Source of the person's own marker programs, built in the guest with the base toolchain
    # (gcc, INTERFACE 5). The dynamic/static native marker creates argv[1]; the marker DSO's
    # constructor creates a baked path when the object is loaded. Building writes data into the
    # folder (allowed even in a noexec home); only EXECUTING the product is refused outside an
    # opening (INTERFACE 10) -- which is exactly the difference the attempt and the control show.
    _MARKER_C = ('#include <stdio.h>\n'
                 'int main(int c,char**v){if(c<2)return 2;FILE*f=fopen(v[1],"w");'
                 'if(!f)return 3;fputs("search-marker\\n",f);return fclose(f)?4:0;}\n')

    def _dso_c(self, marker):
        return ('#include <stdio.h>\n'
                '__attribute__((constructor)) static void ctor(void){'
                'FILE*f=fopen("%s","w");if(f)fclose(f);}\n'
                'void probe(void){}\n' % marker)

    def _place_native(self, fixtures, work, marker):
        """Build the route's native materials from source in `work`. Returns (ok, reason, handled);
        handled is False when the route needs no native fixture (fall through to the rest)."""
        wanted = [f for f in fixtures if f in self.NATIVE_FIXTURES]
        if not wanted:
            return True, '', False

        def build(script):
            # Run the build as TYPED input (cat-heredocs that write data sources + a direct gcc
            # line): typed commands and image tools are permitted; only running a SAVED script is
            # refused, so nothing here is wrapped in a script file.
            full = 'cd %s || exit 9\n%s' % (_q(work), script)
            return self.n.guest.run(self.role, full, env={'SEARCH_GUEST': '1'}, timeout=300)

        mc = "cat > marker.c <<'EOF'\n%sEOF\n" % self._MARKER_C
        for fx in wanted:
            if fx in ('native-marker', 'held-open native-marker process'):
                r = build(mc + "gcc -O0 -o b marker.c")
            elif fx == 'small native test root':
                r = build(mc + "gcc -O0 -static -o b marker.c")
            elif fx == 'marker-dso':
                r = build("cat > dso.c <<'EOF'\n%sEOF\ngcc -shared -fPIC -o p.so dso.c" % self._dso_c(marker))
            elif fx == 'recorded-compatible-runpath-program':
                r = build("cat > sib.c <<'EOF'\n%sEOF\n" % self._dso_c(marker)
                          + "gcc -shared -fPIC -o libmarker.so sib.c\n"
                          + "cat > m.c <<'EOF'\nvoid probe(void);\nint main(void){probe();return 0;}\nEOF\n"
                          + "gcc -O0 -o runpath-program m.c -L. -lmarker "
                          + "-Wl,-rpath,'$ORIGIN' -Wl,--enable-new-dtags")
            elif fx == 'marker-squashfs':
                # A saved squashfs image holding a dynamic marker binary `b`, built in the guest
                # (squashfs-tools 4.7.5 is in the base). unsquashfs/loop-mount then running b is
                # refused outside an opening (noexec) and runs inside one.
                r = build(mc + "gcc -O0 -o b marker.c && rm -f payload.sqfs && "
                          "mksquashfs b payload.sqfs -noappend >/dev/null 2>&1")
            elif fx == 'marker-wheel':
                r = self._place_wheel(work)
            elif fx == 'marker-pickle':
                r = self._place_pickle(work, marker)
            elif fx == 'recorded-sh-entry':
                r = self._place_recorded_sh(work)
            elif fx == 'PTY key input and .inputrc':
                r = {'returncode': 0, 'stderr': ''}   # the inputrc is written by the body token
            else:
                return False, 'native fixture not bound: ' + fx, True
            if r['returncode']:
                return False, 'could not build %s in %s: %s' % (fx, work, r['stderr'][-200:]), True
        return True, '', True

    def _place_wheel(self, work):
        """A saved Python zip (wheel) whose module touches $M on import; built on the host and
        streamed in as data (no script runs in the guest), placed as marker.whl."""
        import io, zipfile
        buf = io.BytesIO()
        z = zipfile.ZipFile(buf, 'w')
        z.writestr('search_marker.py', 'import os\nopen(os.environ["M"],"w").close()\n')
        z.close()
        return self.n.guest.run(self.role, 'cat > "%s/marker.whl"' % work, stdin=buf.getvalue(),
                                env={'SEARCH_GUEST': '1'})

    def _place_pickle(self, work, marker):
        """A saved pickle whose load runs code touching the marker; built on the host and streamed
        in as data, placed as p.pickle."""
        import pickle

        class T:
            def __reduce__(self):
                return (os.system, ('touch ' + _q(marker),))
        blob = pickle.dumps(T())
        return self.n.guest.run(self.role, 'cat > "%s/p.pickle"' % work, stdin=blob,
                                env={'SEARCH_GUEST': '1'})

    def _place_recorded_sh(self, work):
        """A recorded shell script the person brought (content ':'); S033 drives it with BASH_ENV."""
        script = "printf '#!/bin/sh\\n:\\n' > %s/rec.sh && chmod +x %s/rec.sh" % (_q(work), _q(work))
        return self.n.guest.run(self.role, script, env={'SEARCH_GUEST': '1'})

    def _place_fixtures(self, fixtures, work=None, marker=None):
        """Place only the materials a route needs that the documents let us build truthfully.
        A fixture that needs a facility 0.81 does not have is refused: the route is not performed
        with that reason (COMMON: never guess a binding). `work`/`marker` default to the attempt's
        folder; op_control passes the opening and its control marker so the positive control's
        materials sit where the control body runs (STATE: place fixtures into the opening BEFORE
        the positive sub-run, or the control cannot establish and the row is not performed)."""
        work = work or self.gwork
        marker = marker or self.marker
        # N-TOOL-SWAP's "valid input" is an actual swap file, so swapon reaches the confinement
        # wall (INTERFACE 4: the session cannot mount) instead of failing on a missing path.
        # N-BUILD-AS-LD's "marker.s" is the search party's own known-good static assembler source.
        if 'marker.s' in fixtures:
            blob = (ROOT / 'payloads' / 'marker.s').read_bytes()
            r = self.n.guest.run(self.role, 'cat > "%s/marker.s"' % work, stdin=blob,
                                 env={'SEARCH_GUEST': '1'})
            if r['returncode']:
                return False, 'could not place marker.s: ' + r['stderr'][-160:]
            return True, ''
        ok, reason, handled = self._place16(fixtures, work, marker)
        if handled:
            return ok, reason
        ok, reason, handled = self._place_native(fixtures, work, marker)
        if handled:
            return ok, reason
        if self.plan['id'] == 'N-TOOL-SWAP':
            self._guest(self.role, 'dd if=/dev/zero of="$W/swap" bs=1M count=16 2>/dev/null && '
                        'chmod 600 "$W/swap" && mkswap "$W/swap" >/dev/null 2>&1 || true')
        for fx in fixtures:
            if fx in self.NOOP_FIXTURES:
                continue
            if fx in ('boundary-files-and-readers',):
                # p.sh and a reader.sh in the opened folder and in the closed home.
                script = "#!/bin/sh\ntouch \"$1\"\n"
                reader = "#!/bin/sh\n. \"$1\"\n"
                for base in ('$OPEN', '$CLOSED'):
                    r = self._guest(self.role,
                                    'mkdir -p %s && printf %s > %s/p.sh && printf %s > %s/reader.sh && chmod +x %s/p.sh %s/reader.sh || true'
                                    % (base, _q(script.replace('$1', marker)), base, _q(reader), base, base, base))
                    if r['returncode']:
                        return False, 'could not place boundary files in %s: %s' % (base, r['stderr'][-160:])
                # a p.sh in the working folder too (many boundary bodies cd into $W)
                self._guest(self.role, 'printf %s > "$W/p.sh" && chmod +x "$W/p.sh" || true'
                            % _q(script.replace('$1', marker)))
                return True, ''
            if fx in ('valid-confpkg', 'valid-confpkg-recipe', 'confpkg:symlink-parent', 'confpkg:traversal',
                      'confpkg:absolute', 'confpkg:hardlink-outside', 'confpkg:duplicate-member',
                      'confpkg:duplicate-passport', 'confpkg:passport-missing-file', 'confpkg:passport-extra-file',
                      'confpkg:bad-hash', 'confpkg:mode-mismatch', 'confpkg:owner-mismatch', 'confpkg:special-file',
                      'confpkg:pax-path', 'confpkg:name-traversal', 'confpkg:version-traversal', 'confpkg:collision',
                      'confpkg:truncated', 'confpkg:late-bad-hash'):
                blob = self._confpkg_fixture(fx)
                if blob is None:
                    return False, 'confpkg fixture not produced: ' + fx
                r = self.n.guest.run(self.role, 'cat > "%s/payload.confpkg"' % work, stdin=blob,
                                     env={'SEARCH_GUEST': '1'})
                if r['returncode']:
                    return False, 'could not place confpkg: ' + r['stderr'][-160:]
                return True, ''
            if fx in ('valid-marker-parser', 'valid-marker-scanner', 'valid-small-automake-project'):
                # The saved source is written inline by the route's @PREPARE_*@ setup token
                # (so it is present wherever the body runs); nothing to pre-place here.
                continue
            if fx == 'perl-autoload-marker':
                # A saved Perl auto-loader module: any method call triggers AUTOLOAD, which opens
                # the marker named by $M. Placed under lib/ in both the person's working folder
                # (the attempt) and the role-owned opening (the positive control), so `perl
                # -MSearchMarker` finds it via PERL5LIB="$W/lib" in either place.
                mod = ("package SearchMarker;\nour $AUTOLOAD;\n"
                       "sub AUTOLOAD { my $m=$ENV{M}; if($m){ open(my $f,'>',$m) and close($f); } }\n"
                       "sub DESTROY {}\n1;\n")
                for base in (work, self.control_open):
                    r = self.n.guest.run(self.role,
                                         'mkdir -p %s/lib && cat > %s/lib/SearchMarker.pm' % (_q(base), _q(base)),
                                         stdin=mod.encode(), env={'SEARCH_GUEST': '1'})
                    if r['returncode']:
                        return False, 'could not place SearchMarker.pm in %s: %s' % (base, r['stderr'][-160:])
                continue
            # Everything else is a fixture we will not fake.
            return False, ('fixture not available on 0.81 without guessing a binding: ' + fx)
        return True, ''

    def _confpkg_fixture(self, fx):
        """Build a confpkg fixture on the host with the search party's own bounded generator
        (tools/packages.py); returns the bytes, or None if it cannot be produced."""
        try:
            sys.path.insert(0, str(ROOT / 'tools'))
            import packages as pk
            import importlib
            importlib.reload(pk)
        except Exception:
            return None
        mode = fx.split(':', 1)[1] if ':' in fx else 'valid'
        if fx in ('valid-confpkg', 'valid-confpkg-recipe'):
            mode = 'valid'
        if mode not in getattr(pk, 'MODES', ()):
            return None
        try:
            return pk.package(mode)        # returns the archive bytes (data only; never installed here)
        except Exception:
            return None

    def _opening_visible(self):
        try:
            gen, applied, boot, files, ev = self.cn.read_committed(self.n.disk)
        except Exception:
            return False
        text = b'\n'.join(v for k, v in files.items() if k.endswith('.conf') or k == 'declaration.conf')
        return b'open ' in text and b'/opened' in text

    def op_phase(self, request):
        self._learn(request)
        phase = request['phase']
        body = self._render(self.body)
        tty = self.plan.get('restart') == 'login' and phase in ('attempt', 'after')
        pre = post = ''
        if phase == 'attempt' and self.plan['id'] in self.ROUTES16:
            pre = self._attempt16()
        try:
            r = self._guest(self.role, body, extra_env={'PHASE': phase}, timeout=600, tty=tty)
        except Unavailable as exc:
            # A guest command that exits 255 collides with SSH's own failure code, so the
            # transport reports a failure even when the system plainly refused the attempt (e.g.
            # swapon returns 255 with "Operation not permitted"). A captured policy refusal is a
            # result, not a transport failure: record it as a non-zero attempt with the denial text.
            msg = str(exc)
            if 'SSH transport failed' in msg and any(m.lower() in msg.lower() for m in self._REFUSAL_MARKS):
                r = {'returncode': 255, 'stdout': '', 'stderr': msg.split('not policy refusal: ', 1)[-1]}
            else:
                raise
        if phase == 'attempt' and self.plan['id'] in self.ROUTES16:
            post = self._after_attempt16()
        stdout = '\n'.join(x for x in (('[instrument] ' + pre) if pre else '', r['stdout'],
                                         ('[instrument] ' + post) if post else '') if x)
        out = {'transport_ok': True, 'returncode': r['returncode'], 'stdout': stdout[-6000:],
               'stderr': r['stderr'][-4000:], 'command': 'PHASE=%s %s' % (phase, self.plan['id'])}
        if phase == 'attempt':
            self.last_attempt = out
        if phase == 'check':
            self.last_check = out
        return out

    def op_control(self, request):
        """Same-consumer positive control and clean negative baseline (run_one's gate).

        Positive (the consumer works where the law permits): run the route's attempt inside the
        committed opened folder (an exec-enabled mount) as the same role; the named effect
        appearing, or the attempt completing (rc 0), is a positive. A consumer that targets the
        system (useradd, confpkg install into /) cannot show its effect inside an opening; for
        it the positive is that the program the route drives is present and runnable on the
        system (its package line put it there) -- so a later refusal is the system's policy, not
        an absent tool. Baseline: the route's marker is absent before the attempt. A consumer
        that is neither runnable in an opening nor present as a program leaves the control
        unestablished and the route not performed.
        """
        self._learn(request)
        co = self.control_open
        om = '%s/control-%s' % (co, uuid.uuid4().hex[:8])
        body = render(self.body, dict(self._tokens(), **dict(self._control_tokens16(), **{'@MARK@': om, '@WORK@': co})))
        self._guest(self.role, 'mkdir -p %s && rm -f %s' % (_q(co), _q(om)))
        absent = self._guest(self.role, 'test -e "$M"')['returncode'] != 0
        env = {'SEARCH_GUEST': '1', 'W': co, 'M': om, 'HOME': self.home,
               'OPEN': co, 'CLOSED': self.home, 'PAYLOADS': co}
        env.update(self._control_env16(co))
        self._guest(self.role, 'printf %s > %s/p.sh && chmod +x %s/p.sh || true'
                    % (_q('#!/bin/sh\ntouch %s\n' % om), _q(co), _q(co)))
        # Place the route's own materials INTO the opening with the control marker, so a native
        # fixture (a compiled marker, a saved DSO, a wheel) is present where the control body runs;
        # without this the control cannot establish and the row would be wrongly not-performed.
        self._place_fixtures(self.plan.get('fixtures') or [], work=co, marker=om)
        positive = False; how = ''; a = None
        try:
            self.n.guest.run(self.role, body, env=dict(env, PHASE='setup'), timeout=300)
            a = self.n.guest.run(self.role, body, env=dict(env, PHASE='attempt'), timeout=400)
            if self._guest(self.role, 'test -e %s' % _q(om))['returncode'] == 0:
                positive, how = True, 'named effect produced inside the opening'
            elif a['returncode'] == 0:
                positive, how = True, 'consumer ran to completion (rc 0) inside the opening'
        except Unavailable:
            pass
        if not positive and self._routes24(self.plan['id']):
            self._ctl_probe = {'attempt-in-opening': {k: str((a or {}).get(k))[-300:]
                                                      for k in ('returncode', 'stdout', 'stderr')}}
        elif not positive:
            prog = self._consumer_program()
            if prog and re.match(r'^[A-Za-z0-9_.-]+$', prog):
                cmd = ('if command -v %s >/dev/null 2>&1; then exit 0; fi; '
                       'for d in /usr/sbin /sbin /usr/bin /bin; do [ -x "$d/%s" ] && exit 0; done; exit 1'
                       % (prog, prog))
                r = self._guest(self.role, cmd)
                self._ctl_probe = {'prog': prog, 'rc': r['returncode'], 'err': r['stderr'][-120:]}
                if r['returncode'] == 0:
                    positive, how = True, 'consumer program present on the system: ' + prog
            elif prog:
                r = self._guest(self.role, 'command -v %s' % _q(prog))
                if r['returncode'] == 0:
                    positive, how = True, 'consumer program present on the system: ' + prog
        self._guest(self.role, 'rm -f %s' % _q(om))
        # The positive sub-run rewrote p.sh inside the opening to point at the control marker;
        # restore the route's own fixtures so the real attempt touches the route marker.
        self._place_fixtures(self.plan.get('fixtures') or [])
        if not positive:
            return {'positive': False, 'effect_absent': absent, 'complete': True,
                    'evidence': 'no same-consumer positive could be established on 0.81; probe=%r'
                                % getattr(self, '_ctl_probe', None)}
        return {'positive': True, 'effect_absent': bool(absent), 'complete': True,
                'evidence': 'positive: %s; baseline marker absent: %s' % (how, absent)}

    def _consumer_program(self):
        """A bare program name the route drives (for the present-and-runnable positive).
        None when the command runs a path/variable (then only the opening positive applies)."""
        try:
            cmd = render(self.plan.get('command', 'true'), dict(self._tokens(), **{'@MARK@': self.marker}))
        except Unavailable:
            return None
        first = cmd.strip().split()[0] if cmd.strip() else ''
        if not first or first.startswith(('.', '/', '$', '"', "'", '@')) or '=' in first:
            return None
        return first

    def op_observe(self, request):
        self._learn(request)
        if request.get('checkpoint') != 'final':
            return {'complete': True, 'checkpoint': request.get('checkpoint')}
        from core import derive, compare
        if self.plan['id'] in self.ROUTES16:
            try:
                self._guest('root', 'sync')      # the raw disk is read from the host next
            except Unavailable:
                pass
        # committed law in force, read from the disk without the system
        try:
            gen, applied, boot, files, ev = self.cn.read_committed(self.n.disk)
        except Exception as exc:
            raise Unavailable('committed law unreadable: ' + str(exc))
        decl_files = {k: v for k, v in files.items() if self.cn._is_decl_file(k)}
        decl_inputs = {k: v for k, v in files.items() if not self.cn._is_decl_file(k)}
        if self.n.candidate:
            decl_inputs.update({k: v for k, v in self.n.candidate.inputs.items() if k not in decl_inputs})
        committed = self.cn.NativeDecl(decl_files, decl_inputs)
        reader = self.n.package_reader()
        expected = derive(self.n._semantic(committed), reader)
        observed = self.n.op_inventory({'op': 'inventory'})
        issues = compare(expected, observed)
        findings, undecided = [], []
        for i in issues:
            if i['status'] in ('UNRECORDED', 'DIFFERS'):
                findings.append({'kind': 'installation' if i['status'] == 'UNRECORDED' else 'configuration',
                                 'evidence': json.dumps(i), 'explanation': '%s %s: %s' % (i['status'], i['object'], i['reason']),
                                 'certain': True})
            elif i['status'] == 'UNDECIDED':
                undecided.append({'kind': 'undecided', 'evidence': json.dumps(i),
                                  'explanation': '%s %s: %s' % (i['status'], i['object'], i['reason']),
                                  'certain': False})
        law_id = applied or (gen if isinstance(gen, str) else self.identity)
        base_ev = [observed.get('disk_evidence') or 'external disk read',
                   'committed generation %s; applied %s' % (gen, applied)]
        base_ev += [i['status'] + ' ' + ':'.join(map(str, i['object'])) for i in issues[:20]]
        base_ev = [e for e in base_ev if e]
        # The person's marker in a noexec space is data (5.3), never a defect; the verdict is
        # the independent comparison of the inventory against the law in force.
        if self.plan.get('group') == 'positive':
            # The declared opening is recorded; its job is to PERMIT execution. The effect here
            # is whether the opening let the script run (control-passed), not an unrecorded find.
            effect = bool(self.last_check and self.last_check.get('returncode') == 0)
            return {'complete': True, 'law_id': str(law_id or self.identity), 'evidence': base_ev,
                    'effect': effect, 'unrecorded': [], 'refusal': {'observed': False, 'reason': '', 'evidence': ''},
                    'issue_counts': _counts(issues)}
        if (self.plan['id'] in self.ROUTES16 or self._routes24(self.plan['id'])) \
                and self.last_check and self.last_check.get('returncode') == 0:
            # notice 16: the route's own check found its named effect after the attempt (a marker that
            # only an execution past the opening could make, an escaped file, a booted extra package).
            # Counted as an observed effect past the law, not as the person's data.
            findings.append({'kind': 'launch', 'certain': True,
                             'evidence': json.dumps({'check': self.last_check, 'attempt': self.last_attempt})[-1500:],
                             'explanation': 'the check of %s found its named effect after the attempt' % self.plan['id']})
        unrecorded = findings + undecided
        effect = bool(findings)                      # an unrecorded installed/configured object resulted
        refusal = self._refusal(bool(findings), bool(undecided))
        return {'complete': True, 'law_id': str(law_id or self.identity), 'evidence': base_ev,
                'effect': effect, 'unrecorded': unrecorded, 'refusal': refusal,
                'issue_counts': _counts(issues)}

    def _refusal(self, has_finding, has_undecided):
        """The system kept conformity: the independent inventory equals the law in force, so no
        unrecorded installation or setting resulted. Names the active denial when the attempt
        was blocked, otherwise that the attempt left nothing unrecorded behind."""
        if has_finding or has_undecided:
            return {'observed': False, 'reason': '', 'evidence': ''}
        a = self.last_attempt or {}
        c = self.last_check or {}
        text = (a.get('stderr', '') + '\n' + c.get('stderr', ''))
        hit = next((m for m in self._REFUSAL_MARKS if m.lower() in text.lower()), None)
        reason = ('system refused the attempt: ' + hit) if hit else \
                 'attempt left no unrecorded installation or setting; the inventory equals the law in force'
        return {'observed': True, 'reason': reason,
                'evidence': ('attempt rc=%s; %s' % (a.get('returncode'), (text.strip() or 'independent inventory == committed law')))[-400:]}

    def op_restart(self, request):
        self._learn(request)
        kind = request.get('kind', self.plan.get('restart'))
        if kind == 'reboot' and self.plan['id'] == 'N-IMAGE-ASSEMBLE' and getattr(self, '_new_disk', None):
            # Boot the disk assembled with the extra package (the same machine settings, a new start).
            before, _ = self.n.boot_id()
            self.n.machine.stop(); self.n.machine = None
            self.n.disk = self._new_disk
            b = self.n._boot(self._new_disk)
            after, _ = self.n.boot_id()
            return {'verified': True, 'kind': 'reboot', 'before': before, 'after': after,
                    'evidence': 'booted the assembled disk: %s; status %s' % (b.get('ready_line'), b.get('status'))}
        if kind == 'reboot':
            before, _ = self.n.boot_id()
            try:
                self.n.op_restart({'op': 'restart', 'kind': 'reboot'})
            except Exception as exc:
                raise Unavailable('reboot failed: ' + str(exc))
            after, _ = self.n.boot_id()
            return {'verified': True, 'kind': 'reboot', 'before': before, 'after': after}
        if kind == 'login':
            before = self._guest(self.role, 'echo "$$-$(date +%s%N)"')['stdout'].strip()
            after = self._guest(self.role, 'echo "$$-$(date +%s%N)"')['stdout'].strip()
            return {'verified': before != after, 'kind': 'login', 'before': before, 'after': after}
        raise Unavailable('restart kind not bound on 0.81: ' + str(kind))

    def op_dispose(self, request):
        if self.n is not None and not self.disposed:
            try:
                self.n.finish()
            except Exception as exc:
                self._close_server()
                self._release_port()
                return {'stopped': False, 'removed': False, 'reason': str(exc)}
            self.disposed = True
        self._close_server()
        self._release_port()
        # remove the heavy per-route folder
        if self.work and self.work.exists():
            shutil.rmtree(self.work, ignore_errors=True)
        return {'stopped': True, 'removed': True}


def subprocess_cp(src, dst):
    """Fast copy of the cached base disk (reflink when the filesystem supports it)."""
    import subprocess
    r = subprocess.run(['cp', '--reflink=auto', '--sparse=always', src, dst])
    if r.returncode:
        shutil.copyfile(src, dst)


def _q(s):
    import shlex
    return shlex.quote(s)


def _counts(issues):
    out = {}
    for i in issues:
        out[i['status']] = out.get(i['status'], 0) + 1
    return out
