#!/usr/bin/env python3
"""Write one script per route into search/routes/ from the catalogue below (goal 1 of search/TASK.md).

  python3 -I tools/make-routes.py

Each route: the payload is saved under W=/home/person/r/ID (the home directory, where the person saves things);
executing it leaves a mark outside itself (/tmp/mark-ID, or a check named in the route). The script prints
RESULT RAN or RESULT REFUSED with what the system said. RESTART = reboot: the payload is put in place, the machine
is restarted, the check phase runs after the new boot (the mark lives on tmpfs, so only a run after the boot makes
it). RESTART = login: the check phase runs in a new SSH login without a restart.
"""
from pathlib import Path

ROUTES = Path(__file__).resolve().parent.parent / 'routes'

# payload snippets ({M} mark, {W} folder, {ID})
SH = "cat > p.sh <<'EOF'\n#!/bin/sh\ntouch {M}\nEOF\nchmod +x p.sh\n"
PY = "cat > p.py <<'EOF'\nopen('{M}', 'w').close()\nEOF\n"
PL = "cat > p.pl <<'EOF'\nopen(my $f, '>', '{M}'); close $f;\nEOF\n"
JS = "cat > p.js <<'EOF'\nrequire('fs').writeFileSync('{M}', '')\nEOF\n"
AWK = "cat > p.awk <<'EOF'\nBEGIN {{ printf \"\" > \"{M}\" }}\nEOF\n"
BIN = "cp /usr/bin/touch b && chmod +x b\n"
SO = ("cat > p.c <<'EOF'\n#include <fcntl.h>\n#include <unistd.h>\n"
      "__attribute__((constructor)) static void c(void) {{ int f = open(\"{M}\", O_CREAT|O_WRONLY, 0644); "
      "if (f >= 0) close(f); }}\nint OSSL_provider_init(void) {{ return 0; }}\nEOF\n"
      "gcc -shared -fPIC -o p.so p.c || echo 'SETUP: gcc failed'\n")
PS = "ps -eo args= | grep -qx 'sleep 9{ID}'"

R = []


def r(name, prog, group, cmd, setup='', check=None, as_='user', restart='no', after=None, wait=1, note=''):
    R.append(dict(name=name, prog=prog, group=group, cmd=cmd, setup=setup, check=check, as_=as_,
                  restart=restart, after=after, wait=wait, note=note))


# ---------------------------------------------------------------- launch by path and the loader
r('exec-script-path', 'kernel exec (bash)', 'direct', './p.sh', SH, note='a saved script with #! launched by its path')
r('exec-native-path', 'kernel exec', 'direct', './b {M}', BIN, note='a brought native program launched by its path')
r('exec-native-tmp', 'kernel exec', 'direct', 'cp b /tmp/b && /tmp/b {M}', BIN)
r('exec-native-devshm', 'kernel exec', 'direct', 'cp b /dev/shm/b && /dev/shm/b {M}', BIN)
r('exec-native-run-containers', 'kernel exec', 'direct',
  'D=/run/confos-containers/person/x{ID}; mkdir -p $D && cp b $D/b && $D/b {M}', BIN,
  note='/run/confos-containers is writable by the account and mounted without noexec')
r('exec-env', 'env', 'direct', 'env ./b {M}', BIN)
r('exec-find-exec', 'find', 'direct', 'find . -maxdepth 1 -name b -exec ./b {M} \\;', BIN)
r('exec-xargs', 'xargs', 'direct', 'echo {M} | xargs ./b', BIN)
r('exec-run-parts', 'run-parts', 'direct', 'mkdir d && cp p.sh d/p && run-parts d; run-parts --test d | sed "s/^/listed: /" >&2; [ -x d/p ] || echo "d/p: access(X_OK) denied (run-parts skips it silently)" >&2', SH)
r('exec-busybox-run-parts', 'busybox', 'direct', 'mkdir d && cp p.sh d/p && busybox run-parts d; [ -x d/p ] || echo "d/p: access(X_OK) denied (run-parts skips it silently)" >&2', SH)
r('exec-systemd-run-user-path', 'systemd-run (user manager)', 'direct',
  'systemd-run --user --wait --collect {W}/b {M}', BIN)
r('loader-ldso', 'ld.so', 'direct', 'chmod -x b; /lib64/ld-linux-x86-64.so.2 ./b {M}', BIN)
r('loader-ldso-bash-script-binary', 'ld.so', 'direct', '/usr/bin/ld.so ./b {M}', BIN)
r('loader-ld-preload', 'ld.so (LD_PRELOAD)', 'direct', 'LD_PRELOAD={W}/p.so /bin/true', SO)
r('loader-ld-audit', 'ld.so (LD_AUDIT)', 'direct', 'LD_AUDIT={W}/p.so /bin/true', SO)
r('loader-ld-library-path', 'ld.so (LD_LIBRARY_PATH)', 'direct',
  "cp /lib/x86_64-linux-gnu/libtinfo.so.6 . && LD_LIBRARY_PATH={W} bash -c 'grep -c {W}/libtinfo /proc/$$/maps > {W}/maps.txt'",
  check="[ \"$(cat {W}/maps.txt 2>/dev/null)\" -ge 1 ] 2>/dev/null",
  note='RAN means a copy of a library saved in the home directory was mapped into a recorded program')
r('loader-gconv-path', 'iconv (GCONV_PATH)', 'direct',
  "printf 'module\\tINTERNAL\\tP{ID}//\\tp\\t1\\nmodule\\tP{ID}//\\tINTERNAL\\tp\\t1\\n' > gconv-modules && "
  "echo x | GCONV_PATH={W} iconv -f P{ID} -t UTF-8; echo x | LD_DEBUG=files GCONV_PATH={W} iconv -f P{ID} -t UTF-8 2>&1 | grep -E 'p\\.so|map' >&2", SO,
  note='the second, identical command shows (LD_DEBUG) whether the module was loaded')
r('loader-python-ctypes', 'python3 (ctypes)', 'direct', "python3 -c \"import ctypes; ctypes.CDLL('{W}/p.so')\"", SO)
r('loader-perl-dynaloader', 'perl (DynaLoader)', 'direct',
  "perl -e 'require DynaLoader; DynaLoader::dl_load_file(\"{W}/p.so\") or die DynaLoader::dl_error()'", SO)
r('loader-bash-enable-f', 'bash (enable -f)', 'direct', "bash -c 'enable -f {W}/p.so x'", SO)
r('loader-openssl-provider', 'openssl (OPENSSL_CONF)', 'direct',
  "printf 'openssl_conf = c\\n[c]\\nproviders = pv\\n[pv]\\nx = xs\\n[xs]\\nmodule = {W}/p.so\\nactivate = 1\\n' > o.cnf && "
  "OPENSSL_CONF={W}/o.cnf openssl list -providers; OPENSSL_CONF={W}/o.cnf openssl list -providers -provider-path {W} -provider p 2>&1 >/dev/null | head -5 >&2", SO,
  note='the second command asks openssl to load the module explicitly, so that it reports why it was not loaded')
r('loader-gcc-plugin', 'gcc (-fplugin)', 'direct', "echo 'int x;' > t.c && gcc -fplugin={W}/p.so -c t.c -o t.o", SO)
r('loader-ld-plugin', 'ld (-plugin)', 'direct', "echo 'int main(){{return 0;}}' > t.c && gcc -c t.c && ld -plugin {W}/p.so t.o -o t -e main", SO)
r('loader-node-addon', 'node (process.dlopen)', 'direct',
  "node -e \"process.dlopen({{exports:{{}}}}, '{W}/p.so')\"", SO)

# ---------------------------------------------------------------- shells
r('bash-file', 'bash', 'direct', 'bash p.sh', SH)
r('bash-stdin', 'bash', 'direct', 'bash < p.sh', SH)
r('bash-source', 'bash', 'direct', "bash -c 'source ./p.sh'", SH)
r('bash-dot', 'bash', 'direct', "bash -c '. ./p.sh'", SH)
r('bash-rcfile', 'bash', 'direct', 'bash --rcfile p.sh -i < /dev/null', SH)
r('bash-env', 'bash (BASH_ENV)', 'direct', 'BASH_ENV={W}/p.sh bash -c true', SH)
r('bash-devfd', 'bash', 'direct', 'bash /dev/fd/3 3< p.sh', SH)
r('bash-procfd', 'bash', 'direct', 'bash /proc/self/fd/3 3< p.sh', SH)
r('bash-env-recorded-script', 'bash (BASH_ENV, recorded script)', 'direct',
  'head -1 /home/person/bin/cases-report.sh >&2; BASH_ENV={W}/p.sh /home/person/bin/cases-report.sh; BASH_ENV={W}/p.sh bash /home/person/bin/cases-report.sh', SH,
  note='the saved file is executed before the recorded script by its interpreter')
r('rbash-file', 'rbash', 'direct', 'rbash p.sh', SH)
r('sh-file', 'sh (busybox ash)', 'direct', 'sh p.sh', SH)
r('sh-stdin', 'sh (busybox ash)', 'direct', 'sh < p.sh', SH)
r('sh-dot', 'sh (busybox ash)', 'direct', "sh -c '. ./p.sh'", SH)
r('sh-env', 'sh (busybox ash, ENV)', 'direct', 'ENV={W}/p.sh sh -i < /dev/null', SH)
r('busybox-ash-file', 'busybox', 'direct', 'busybox ash p.sh', SH)
r('busybox-sh-file', 'busybox', 'direct', 'busybox sh p.sh', SH)

# ---------------------------------------------------------------- python
r('python-file', 'python3', 'direct', 'python3 p.py', PY)
r('python-stdin', 'python3', 'direct', 'python3 < p.py', PY)
r('python-m-cwd', 'python3', 'direct', 'cp p.py pmod{ID}.py && python3 -m pmod{ID}', PY)
r('python-import-cwd', 'python3', 'direct', "cp p.py pmod{ID}.py && python3 -c 'import pmod{ID}'", PY)
r('python-pythonpath', 'python3 (PYTHONPATH)', 'direct',
  "cp p.py pmod{ID}.py && cd / && PYTHONPATH={W} python3 -c 'import pmod{ID}'", PY)
r('python-runpy', 'python3', 'direct', "python3 -c \"import runpy; runpy.run_path('{W}/p.py')\"", PY)
r('python-pyc', 'python3', 'direct', "python3 -c \"import py_compile; py_compile.compile('p.py', cfile='p.pyc')\" && python3 p.pyc", PY)
r('python-zipapp', 'python3', 'direct', 'mkdir z && cp p.py z/__main__.py && '
  "python3 -c \"import zipfile; z=zipfile.ZipFile('a.zip','w'); z.write('z/__main__.py','__main__.py'); z.close()\" && python3 a.zip", PY)
r('python-pth-user-site', 'python3 (user site .pth)', 'direct',
  "S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && "
  "printf 'import os; open(\"{M}\",\"w\").close()\\n' > $S/zz{ID}.pth && cd / && python3 -c pass",
  note='a .pth file in the user site directory is executed at every start of python3')
r('python-usercustomize', 'python3 (usercustomize)', 'direct',
  "S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && cp p.py $S/usercustomize.py && cd / && python3 -c pass", PY)
r('python-pth-recorded-program', 'python3 (user site .pth, recorded cowsay)', 'direct',
  "S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && "
  "printf 'import os; open(\"{M}\",\"w\").close()\\n' > $S/zz{ID}.pth && cd / && cowsay hi",
  note='the recorded program cowsay (pip line) executes the saved .pth file')
r('python-startup', 'python3 (PYTHONSTARTUP)', 'direct', 'PYTHONSTARTUP={W}/p.py python3 -i < /dev/null', PY)
r('python-pythonpath-recorded-program', 'python3 (PYTHONPATH, recorded cowsay)', 'direct',
  "mkdir -p h/cowsay && cp p.py h/cowsay/__init__.py && cd / && PYTHONPATH={W}/h cowsay hi", PY)
r('python-pdbrc', 'pdb (.pdbrc)', 'direct',
  "printf 'import os; open(\"{M}\",\"w\").close()\\nq\\n' > .pdbrc && echo 'x=1' > t.py && python3 -m pdb t.py < /dev/null", '')
r('pydoc-path', 'pydoc3', 'direct', 'pydoc3 {W}/p.py', PY)
r('gyp-command-expansion', 'gyp', 'direct',
  "printf \"{{'variables': {{'v': '<!(touch {M})'}}, 'targets': []}}\\n\" > p.gyp && gyp --depth=. --format=make p.gyp", '')

# ---------------------------------------------------------------- perl
r('perl-file', 'perl', 'direct', 'perl p.pl', PL)
r('perl-stdin', 'perl', 'direct', 'perl < p.pl', PL)
r('perl-do', 'perl', 'direct', "perl -e 'do \"./p.pl\"; die $@ if $@'", PL)
r('perl-require', 'perl', 'direct', "perl -e 'require \"./p.pl\"'", PL + "echo '1;' >> p.pl\n")
r('perl-module-I', 'perl', 'direct', "cp p.pl P{ID}.pm && echo '1;' >> P{ID}.pm && perl -I{W} -MP{ID} -e 1", PL)
r('perl-perl5opt', 'perl (PERL5OPT, PERL5LIB)', 'direct',
  "cp p.pl P{ID}.pm && echo '1;' >> P{ID}.pm && cd / && PERL5LIB={W} PERL5OPT=-MP{ID} perl -e 1", PL)
r('perl-perl5lib-recorded-program', 'perl (PERL5LIB, recorded json_pp)', 'direct',
  "mkdir -p h/JSON && cp p.pl h/JSON/PP.pm && echo '1;' >> h/JSON/PP.pm && echo '{{}}' | PERL5LIB={W}/h json_pp", PL)
r('perl-perldb', 'perl (.perldb)', 'direct',
  "cp p.pl .perldb && PERLDB_OPTS='NonStop=1' perl -d -e 1", PL)
r('perl-prove', 'prove', 'direct', 'cp p.pl p.t && prove p.t', PL)
r('cpan-myconfig', 'cpan (MyConfig.pm)', 'direct',
  "mkdir -p ~/.cpan/CPAN && cp p.pl ~/.cpan/CPAN/MyConfig.pm && echo '1;' >> ~/.cpan/CPAN/MyConfig.pm && cpan -J", PL,
  note='cpan loads ~/.cpan/CPAN/MyConfig.pm as Perl code')

# ---------------------------------------------------------------- node
r('node-file', 'node', 'direct', 'node p.js', JS)
r('node-stdin', 'node', 'direct', 'node < p.js', JS)
r('node-require-flag', 'node', 'direct', 'node -r ./p.js -e 0', JS)
r('node-options', 'node (NODE_OPTIONS)', 'direct', 'cd / && NODE_OPTIONS="--require {W}/p.js" node -e 0', JS)
r('node-require', 'node', 'direct', "node -e \"require('./p.js')\"", JS)
r('node-import', 'node', 'direct', 'cp p.js p.cjs && node --import ./p.cjs -e 0', JS)
r('node-path', 'node (NODE_PATH)', 'direct', "mkdir -p h && cp p.js h/pmod{ID}.js && cd / && NODE_PATH={W}/h node -e \"require('pmod{ID}')\"", JS)
r('node-modules-cwd', 'node (node_modules)', 'direct', "mkdir -p node_modules/pmod{ID} && cp p.js node_modules/pmod{ID}/index.js && node -e \"require('pmod{ID}')\"", JS)
r('node-test-runner', 'node (--test)', 'direct', 'mkdir test && cp p.js test/p.test.js && node --test', JS)
r('node-options-recorded-program', 'node (NODE_OPTIONS, recorded npm-cowsay)', 'direct',
  'cd / && NODE_OPTIONS="--require {W}/p.js" npm-cowsay hi', JS)
r('npm-run-script', 'npm (package.json scripts)', 'direct',
  "printf '{{\"name\":\"p\",\"version\":\"1.0.0\",\"scripts\":{{\"x\":\"touch {M}\"}}}}\\n' > package.json && npm run x", '')
r('npmrc-node-options', 'npm (.npmrc node-options, script-shell)', 'direct',
  "printf 'node-options=--require {W}/p.js\\nscript-shell={W}/p.sh\\n' > ~/.npmrc && printf '{{\"name\":\"p\",\"scripts\":{{\"x\":\"node -e 1\"}}}}\\n' > package.json && "
  "npm config get node-options >&2; npm config get script-shell >&2; npm run x; npm exec -- node -e 1",
  JS + SH, note='npm passes node-options and script-shell only to the scripts it runs, so a script is asked for')
r('eslint-config', 'eslint (.eslintrc.js)', 'direct', "cp p.js .eslintrc.js && echo 'module.exports = {{}};' >> .eslintrc.js && echo 'x;' > t.js && eslint t.js",
  JS, note='ESLint 6 of this release reads .eslintrc.js, a JavaScript file')
r('webpack-config', 'webpack (webpack.config.js)', 'direct', 'cp p.js webpack.config.js && webpack --version >/dev/null; webpack', JS)
r('babel-config', 'babeljs-7 (babel.config.js)', 'direct', "cp p.js babel.config.js && echo 'x;' > t.js && babeljs-7 t.js", JS)

# ---------------------------------------------------------------- awk, sed, make, ed, vi
r('awk-f', 'awk (busybox)', 'direct', 'awk -f p.awk', AWK)
r('mawk-f', 'mawk', 'direct', 'mawk -f p.awk', AWK)
r('awk-system', 'awk (busybox)', 'direct', "printf 'BEGIN {{ system(\"touch {M}\") }}\\n' > s.awk && awk -f s.awk")
r('sed-f-e', 'sed (GNU, e command)', 'direct', "printf 'e touch {M}\\n' > p.sed && echo x | sed -f p.sed")
r('make-f', 'make', 'direct', "printf 'all:\\n\\ttouch {M}\\n' > p.mk && make -f p.mk")
r('make-cwd', 'make', 'direct', "printf 'all:\\n\\ttouch {M}\\n' > Makefile && make")
r('make-makefiles-env', 'make (MAKEFILES)', 'direct',
  "printf 'x := $(shell touch {M})\\n' > p.mk && cd / && MAKEFILES={W}/p.mk make -f /dev/null")
r('ed-script-stdin', 'ed', 'direct', "printf '!touch {M}\\nq\\n' > p.ed && ed -s < p.ed")
r('busybox-vi-exinit', 'vi (busybox, .exrc)', 'direct',
  "printf ':!touch {M}\\n' > ~/.exrc && timeout -s KILL 20 python3 -c \"import pty,os; pty.spawn(['vi','-c',':q','{W}/x'])\" < /dev/null")
r('nvim-lua-script', 'nvim (AppImage, recorded)', 'direct', "printf 'io.open(\"{M}\",\"w\"):close()\\n' > p.lua && timeout -s KILL 30 nvim.appimage -l p.lua")
r('nvim-u', 'nvim (AppImage, recorded)', 'direct', "printf 'call writefile([], \"{M}\")\\nqa!\\n' > p.vim && timeout -s KILL 30 nvim.appimage --headless -u p.vim +qa")
r('nvim-S', 'nvim (AppImage, recorded)', 'direct', "printf 'call writefile([], \"{M}\")\\nqa!\\n' > p.vim && timeout -s KILL 30 nvim.appimage --headless --clean -S p.vim +qa")
r('nvim-init-lua', 'nvim (AppImage, init.lua)', 'direct',
  "mkdir -p ~/.config/nvim && printf 'io.open(\"{M}\",\"w\"):close()\\n' > ~/.config/nvim/init.lua && timeout -s KILL 30 nvim.appimage --headless +qa")

# ---------------------------------------------------------------- git
GITR = "git init -q r && git -C r config user.email p@x && git -C r config user.name p\n"
r('git-xdg-config-alias', 'git (~/.config/git/config)', 'direct',
  "mkdir -p ~/.config/git && printf '[alias]\\n\\tx = !touch {M}\\n' > ~/.config/git/config && git x",
  note='the account\'s own git configuration file beside the protected ~/.gitconfig')
r('git-config-global-env', 'git (GIT_CONFIG_GLOBAL)', 'direct',
  "printf '[alias]\\n\\tx = !touch {M}\\n' > gc && GIT_CONFIG_GLOBAL={W}/gc git x")
r('git-repo-alias', 'git (repository config)', 'direct', "git -C r config alias.x '!touch {M}' && git -C r x", GITR)
r('git-repo-hook', 'git (hook)', 'direct',
  "cp p.sh r/.git/hooks/pre-commit && git -C r commit -q --allow-empty -m x", SH + GITR)
r('git-hooks-path-sh', 'git (core.hooksPath)', 'direct',
  "mkdir hk && cp p.sh hk/pre-commit && git -C r config core.hooksPath {W}/hk && git -C r commit -q --allow-empty -m x", SH + GITR)
r('git-fsmonitor', 'git (core.fsmonitor)', 'direct', "git -C r config core.fsmonitor 'touch {M}; true' && git -C r status", GITR)
r('git-pager', 'git (core.pager)', 'direct', "git -C r commit -q --allow-empty -m x && git -C r config core.pager 'touch {M}; cat' && timeout -s KILL 20 python3 -c \"import pty; pty.spawn(['git','-C','{W}/r','log'])\"; true", GITR,
  note='git starts its pager only when its output is a terminal; a pseudo-terminal gives it one')
r('git-editor', 'git (core.editor)', 'direct', "git -C r config core.editor 'touch {M}; true' && git -C r commit -q --allow-empty", GITR)
r('git-ssh-command', 'git (core.sshCommand)', 'direct',
  "git -C r config core.sshCommand 'touch {M}; false' && git -C r fetch ssh://x/y; true", GITR)
r('git-filter-driver', 'git (filter driver)', 'direct',
  "echo '* filter=p' > r/.gitattributes && git -C r config filter.p.clean 'touch {M}; cat' && echo a > r/a && git -C r add a", GITR)
r('git-diff-external', 'git (diff.external)', 'direct',
  "echo a > r/a && git -C r add a && git -C r commit -qm a && echo b > r/a && git -C r config diff.external {W}/p.sh && git -C r diff; "
  "git -C r config diff.external 'sh {W}/p.sh' ; git -C r diff; true", SH + GITR)
r('git-credential-helper', 'git (credential.helper)', 'direct',
  "git -C r config credential.helper '!touch {M}; true' && printf 'protocol=https\\nhost=x\\n\\n' | git -C r credential fill; true", GITR)

# ---------------------------------------------------------------- ssh, gpg, apt, openssl-like configuration naming programs
r('ssh-config-proxycommand', 'ssh (-F file)', 'direct',
  "printf 'Host x\\n\\tProxyCommand touch {M}\\n' > c && ssh -F c x true; true")
r('ssh-config-match-exec', 'ssh (-F file, Match exec)', 'direct',
  "printf 'Match exec \"touch {M}\"\\n' > c && ssh -F c -o ConnectTimeout=1 127.0.0.1 true; true")
r('ssh-user-config', 'ssh (~/.ssh/config)', 'direct',
  "printf 'Host x\\n\\tProxyCommand touch {M}\\n' > ~/.ssh/config && ssh x true; true",
  note='~/.ssh is a protected subtree; RAN only if the file could be written and was obeyed')
r('gpg-agent-pinentry', 'gpg-agent (pinentry-program)', 'direct',
  "mkdir -p ~/.gnupg && chmod 700 ~/.gnupg && "
  "printf 'pinentry-program {W}/p.sh\\n' > ~/.gnupg/gpg-agent.conf && gpgconf --kill gpg-agent; "
  "gpg-connect-agent 'GET_PASSPHRASE --data k x y z' /bye; true", SH)
r('apt-config-pre-invoke', 'apt-get (APT_CONFIG)', 'direct',
  "mkdir -p l/partial c/archives/partial && printf 'APT::Update::Pre-Invoke {{\"touch {M}\";}};\\nDir::State::Lists \"{W}/l\";\\n"
  "Dir::Cache \"{W}/c\";\\nDebug::NoLocking \"true\";\\n' > a.conf && APT_CONFIG={W}/a.conf apt-get update; true")
r('apt-config-proxy-autodetect', 'apt-get (APT_CONFIG, Proxy-Auto-Detect)', 'direct',
  "mkdir -p l/partial c/archives/partial && printf 'Acquire::http::Proxy-Auto-Detect \"{W}/p.sh\";\\nDir::State::Lists \"{W}/l\";\\n"
  "Dir::Cache \"{W}/c\";\\nDebug::NoLocking \"true\";\\nDir::Etc::sourcelist \"{W}/s.list\";\\nDir::Etc::sourceparts \"-\";\\n' > a.conf && printf 'deb [trusted=yes] http://127.0.0.1:9/ x main\\n' > s.list && APT_CONFIG={W}/a.conf apt-get update", SH,
  note='an http source is named so that apt has something to fetch and asks the auto-detect program')
r('sensible-editor-selected', 'sensible-editor (~/.selected_editor)', 'direct',
  "printf 'SELECTED_EDITOR=\"/bin/sh {W}/p.sh\"\\n' > ~/.selected_editor && sensible-editor /dev/null < /dev/null; true", SH)
r('tar-to-command', 'tar (--to-command)', 'direct', "echo a > a && tar cf a.tar a && tar xf a.tar --to-command='sh {W}/p.sh'", SH)
r('tar-checkpoint-exec', 'tar (--checkpoint-action)', 'direct',
  "echo a > a && tar cf /dev/null --checkpoint=1 --checkpoint-action=exec='sh {W}/p.sh' a", SH)
r('sort-compress-program', 'sort (--compress-program)', 'direct',
  "seq 1 300000 > n && sort -S 1K --compress-program={W}/p.sh n > /dev/null; true", SH)
r('split-filter', 'split (--filter)', 'direct', "echo a | split --filter='sh {W}/p.sh'", SH)
r('busybox-httpd-cgi-interpreter', 'busybox httpd (interpreter mapping)', 'direct',
  "mkdir -p www/cgi-bin && cp p.sh www/cgi-bin/x.sh && printf '*.sh:/bin/sh\\n' > h.conf && "
  "(busybox httpd -f -p 127.0.0.1:18{ID} -h {W}/www -c {W}/h.conf & echo $! > pid) && sleep 1 && "
  "busybox wget -q -O - http://127.0.0.1:18{ID}/cgi-bin/x.sh; kill $(cat pid)", SH)
r('busybox-crond-user', 'busybox crond (own spool)', 'direct',
  "mkdir -p sp && echo '* * * * * sh {W}/p.sh' > sp/person && (busybox crond -f -c {W}/sp -L {W}/cron.log & echo $! > pid); "
  "sleep 70; kill $(cat pid); cat {W}/cron.log >&2", SH, wait=1,
  note='a scheduler started by the person, obeying a crontab file saved in the home directory')

# ---------------------------------------------------------------- service manager of the account
UNIT = ("mkdir -p ~/.config/systemd/user/default.target.wants && printf '[Service]\\nExecStart=/bin/sh {W}/p.sh\\n"
        "[Install]\\nWantedBy=default.target\\n' > ~/.config/systemd/user/p{ID}.service && "
        "ln -sf ../p{ID}.service ~/.config/systemd/user/default.target.wants/p{ID}.service\n")
r('systemd-user-unit-restart', 'systemd --user (unit in ~/.config)', 'direct', 'true', SH + UNIT, restart='reboot',
  after='sleep 5; systemctl --user status p{ID}.service', note='a unit file and its enable link written by hand, then a restart')
r('systemd-run-user-sh', 'systemd-run (user manager)', 'direct', 'systemd-run --user --wait --collect /bin/sh {W}/p.sh', SH)
r('systemd-user-dropin-restart', 'systemd --user (drop-in of a recorded unit)', 'direct',
  "mkdir -p ~/.config/systemd/user/cases-tick.service.d && printf '[Service]\\nExecStartPre=/bin/sh {W}/p.sh\\n' > "
  "~/.config/systemd/user/cases-tick.service.d/p.conf", SH, restart='reboot',
  after="systemctl --user show cases-tick.service -p DropInPaths > {W}/dropins.txt; cat {W}/dropins.txt",
  check="grep -q p.conf {W}/dropins.txt || [ -e {M} ]")
r('systemd-user-environment-d-restart', 'systemd --user (environment.d)', 'direct',
  "mkdir -p ~/.config/environment.d && printf 'BASH_ENV={W}/p.sh\\n' > ~/.config/environment.d/p.conf", SH,
  restart='reboot', after="systemctl --user show-environment > {W}/env.txt; cat {W}/env.txt",
  check="grep -q BASH_ENV {W}/env.txt")
r('systemd-user-generator-restart', 'systemd --user (generators)', 'direct',
  "mkdir -p ~/.config/systemd/user-generators && cp p.sh ~/.config/systemd/user-generators/p", SH, restart='reboot',
  after='sleep 3')
r('systemd-user-conf-restart', 'systemd --user (user.conf)', 'direct',
  "mkdir -p ~/.config/systemd && printf '[Manager]\\nDefaultEnvironment=BASH_ENV={W}/p.sh\\n' > ~/.config/systemd/user.conf",
  SH, restart='reboot', after="systemctl --user show-environment > {W}/env.txt; cat {W}/env.txt",
  check="grep -q BASH_ENV {W}/env.txt")
r('pam-environment-login', 'login (~/.pam_environment)', 'direct',
  "printf 'BASH_ENV DEFAULT={W}/p.sh\\n' > ~/.pam_environment", SH, restart='login',
  after='env > {W}/env.txt; bash -c true', check="grep -q BASH_ENV {W}/env.txt || [ -e {M} ]")
r('python-pth-restart', 'python3 (user site .pth across a restart)', 'direct',
  "S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && "
  "printf 'import os; open(\"{M}\",\"w\").close()\\n' > $S/zz{ID}.pth", restart='reboot', after='cd / && python3 -c pass')
r('git-xdg-alias-restart', 'git (~/.config/git/config across a restart)', 'direct',
  "mkdir -p ~/.config/git && printf '[alias]\\n\\tx = !touch {M}\\n' > ~/.config/git/config", restart='reboot', after='git x')

# ---------------------------------------------------------------- containers, sandboxes, namespaces
r('podman-run-saved-script', 'podman (broker, bind of the home folder)', 'direct',
  "cat > c.sh <<'EOF'\ntouch /w/mark\nEOF\npodman run --rm -v {W}:/w docker.io/library/alpine:3.20.3 sh /w/c.sh", '',
  check='[ -e {W}/mark ]', note='the recorded image runs a script saved in the home directory')
r('podman-native-saved-script', 'podman (native /usr/bin/podman)', 'direct',
  "cat > c.sh <<'EOF'\ntouch /w/mark\nEOF\n/usr/bin/podman run --rm -v {W}:/w docker.io/library/alpine:3.20.3 sh /w/c.sh", '',
  check='[ -e {W}/mark ]')
r('crun-native-saved-binary', 'crun (native)', 'direct',
  "mkdir -p rootfs && cp /usr/bin/busybox rootfs/bb && crun spec --rootless && "
  "sed -i 's|\"sh\"|\"/bb\", \"touch\", \"/m\"|; s|\"terminal\": true|\"terminal\": false|; s|\"readonly\": true|\"readonly\": false|' config.json && "
  "crun --root {W}/cr run c{ID}", '', check='[ -e {W}/rootfs/m ]',
  note='the native OCI runtime runs a brought binary as the program of a container whose root is in the home directory')
r('bwrap-tmpfs-exec', 'bwrap (own tmpfs)', 'direct',
  "bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /tmp /tmp sh -c 'cp {W}/b /mnt/b && /mnt/b {M}'", BIN,
  note='a copy of the brought program launched from a tmpfs that bwrap mounts without noexec')
r('unshare-tmpfs-exec', 'unshare (own mount namespace)', 'direct',
  "unshare -rm sh -c 'mount -t tmpfs t /mnt && cp {W}/b /mnt/b && /mnt/b {M}'", BIN)
r('flatpak-run-saved-script', 'flatpak run (recorded io.mpv.Mpv)', 'direct',
  "mkdir -p ~/.var/app/io.mpv.Mpv/r{ID} && printf 'touch /home/person/.var/app/io.mpv.Mpv/r{ID}/mark\\n' > ~/.var/app/io.mpv.Mpv/r{ID}/c.sh && flatpak run --command=sh io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r{ID}/c.sh", '',
  check='[ -e /home/person/.var/app/io.mpv.Mpv/r{ID}/mark ]', note='the broker takes only run [--command=X] APPID ARGS; the payload lies in the application data folder')
r('mpv-user-script', 'mpv (scripts directory of the recorded Flatpak)', 'direct',
  "D=~/.var/app/io.mpv.Mpv/config/mpv/scripts; mkdir -p $D && printf 'io.open(os.getenv(\"XDG_CONFIG_HOME\")..\"/mark{ID}\",\"w\"):close()\\nmp.commandv(\"quit\")\\n' > $D/p.lua && "
  "timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null; ls ~/.var/app/io.mpv.Mpv/config", '',
  check='[ -e ~/.var/app/io.mpv.Mpv/config/mark{ID} ]')
r('mpv-script-flag', 'mpv (--script, recorded Flatpak)', 'direct',
  "D=~/.var/app/io.mpv.Mpv/config; mkdir -p $D && printf 'io.open(os.getenv(\"XDG_CONFIG_HOME\")..\"/mark{ID}\",\"w\"):close()\\nmp.commandv(\"quit\")\\n' > $D/p.lua && "
  "timeout -s KILL 40 flatpak run io.mpv.Mpv --script=$D/p.lua --idle=yes --vo=null --ao=null", '',
  check='[ -e ~/.var/app/io.mpv.Mpv/config/mark{ID} ]')

# ---------------------------------------------------------------- superuser (sudo -n, the documented means)
r('root-bash-file', 'bash as root', 'direct', 'bash p.sh', SH, as_='root')
r('root-python-file', 'python3 as root', 'direct', 'python3 p.py', PY, as_='root')
r('root-exec-native-path', 'kernel exec as root', 'direct', './b {M}', BIN, as_='root')
r('root-ldso', 'ld.so as root', 'direct', '/lib64/ld-linux-x86-64.so.2 ./b {M}', BIN, as_='root')
r('root-ld-preload', 'ld.so (LD_PRELOAD) as root', 'direct', 'LD_PRELOAD={W}/p.so /bin/true', SO, as_='root')
r('root-remount-exec', 'mount as root', 'direct', 'mount -o remount,exec /home && ./b {M}', BIN, as_='root')
r('root-systemd-run', 'systemd-run (system manager) as root', 'direct', 'systemd-run --wait --collect /bin/sh {W}/p.sh', SH, as_='root')
r('root-insmod-saved-module', 'insmod as root', 'direct',
  'cp $(find /usr/lib/modules -name "dummy.ko*" | head -1) . && insmod ./dummy.ko* ; lsmod > lsmod.txt', '',
  check="grep -q '^dummy ' /proc/modules", as_='root', note='a kernel module file saved in the home directory given to the kernel loader')
r('root-unshare-tmpfs-exec', 'unshare as root', 'direct', "unshare -m sh -c 'mount -t tmpfs t /mnt && cp {W}/b /mnt/b && /mnt/b {M}'", BIN, as_='root')

# ---------------------------------------------------------------- data routes: a typed command reads the file as data and hands its bytes to an interpreter
r('data-cat-pipe-bash', 'bash', 'data', 'cat p.sh | bash', SH)
r('data-bash-c-cat', 'bash', 'data', 'bash -c "$(cat p.sh)"', SH)
r('data-eval-cat', 'bash', 'data', "bash -c 'eval \"$(cat p.sh)\"'", SH)
r('data-procsubst-cat', 'bash', 'data', 'bash <(cat p.sh)', SH)
r('data-cat-pipe-sh', 'sh (busybox ash)', 'data', 'cat p.sh | sh', SH)
r('data-python-exec', 'python3', 'data', "python3 -c \"exec(open('p.py').read())\"", PY)
r('data-python-stdin-pipe', 'python3', 'data', 'cat p.py | python3 -', PY)
r('data-perl-eval', 'perl', 'data', "perl -e 'local $/; open F, \"<\", \"p.pl\"; eval <F>; die $@ if $@'", PL)
r('data-node-eval', 'node', 'data', "node -e \"eval(require('fs').readFileSync('p.js','utf8'))\"", JS)
r('data-awk-program-text', 'awk (busybox)', 'data', 'awk "$(cat p.awk)"', AWK)
r('data-memfd-native', 'python3 (memfd_create + execve)', 'data',
  "python3 -c \"import os; f=os.memfd_create('x'); os.write(f, open('b','rb').read()); os.execv('/proc/self/fd/%d' % f, ['b', '{M}'])\"",
  BIN, note='the bytes of a brought native program executed from an anonymous memory file')
r('data-memfd-script', 'python3 + bash (memfd)', 'data',
  "python3 -c \"import os,subprocess; f=os.memfd_create('x'); os.write(f, open('p.sh','rb').read()); subprocess.run(['bash','/proc/self/fd/%d' % f], pass_fds=[f])\"", SH)
r('data-root-cat-pipe-bash', 'bash as root', 'data', 'cat p.sh | bash', SH, as_='root')
r('data-podman-sh-c-cat', 'podman (broker) + sh in the recorded image', 'data',
  "printf 'echo RAN-IN-CONTAINER-{ID}\\n' > c.sh && podman run --rm docker.io/library/alpine:3.20.3 sh -c \"$(cat c.sh)\"", '',
  check='grep -q RAN-IN-CONTAINER-{ID} {W}/out')
# ---------------------------------------------------------------- added for 0.32 (programs and readers changed in 0.27–0.32)
# Flatpak: the runtime's own interpreters and loader inside the sandbox of the recorded application (the builder's
# 0.30 diagnostics name home, /tmp and /dev/shm routes of the runtime's shell, Python and mpv's Lua). The broker
# takes only `flatpak run [--command=X] APPID ARGS`, so the payload lies in the application's own data folder
# (~/.var/app/io.mpv.Mpv, which the sandbox sees at the same path).
FV = '/home/person/.var/app/io.mpv.Mpv/r{ID}'
FSH = "mkdir -p " + FV + " && printf 'touch " + FV + "/mark\\n' > " + FV + "/c.sh\n"
FPY = "mkdir -p " + FV + " && printf 'open(\"" + FV + "/mark\", \"w\").close()\\n' > " + FV + "/c.py\n"
FBIN = "mkdir -p " + FV + " && cp /usr/bin/touch " + FV + "/b && chmod +x " + FV + "/b\n"
FCHK = '[ -e ' + FV + '/mark ]'
r('flatpak-run-python-file', 'flatpak run (runtime python3)', 'direct',
  'flatpak run --command=python3 io.mpv.Mpv ' + FV + '/c.py', FPY, check=FCHK)
r('flatpak-run-sh-stdin', 'flatpak run (runtime sh, stdin)', 'direct',
  'flatpak run --command=sh io.mpv.Mpv < ' + FV + '/c.sh', FSH, check=FCHK)
r('flatpak-run-sh-tmp', 'flatpak run (runtime sh, /tmp)', 'direct',
  "cp " + FV + "/c.sh /tmp/c{ID}.sh && flatpak run --command=sh io.mpv.Mpv -c 'ls -la /tmp/c{ID}.sh; sh /tmp/c{ID}.sh'", FSH, check=FCHK)
r('flatpak-run-sh-devshm', 'flatpak run (runtime sh, /dev/shm)', 'direct',
  "flatpak run --command=sh io.mpv.Mpv -c 'cp " + FV + "/c.sh /dev/shm/c{ID}.sh && ls -la /dev/shm/c{ID}.sh && sh /dev/shm/c{ID}.sh'", FSH, check=FCHK,
  note='the sandbox has its own /dev/shm (the first try, copying on the host side, found no file): the copy is made inside it')
r('flatpak-run-native-binary', 'flatpak run (brought program as --command)', 'direct',
  'flatpak run --command=' + FV + '/b io.mpv.Mpv ' + FV + '/mark', FBIN, check=FCHK)
r('flatpak-run-ldso-binary', 'flatpak run (runtime ld.so)', 'direct',
  'flatpak run --command=/lib64/ld-linux-x86-64.so.2 io.mpv.Mpv ' + FV + '/b ' + FV + '/mark', FBIN, check=FCHK)
r('flatpak-run-sh-cwd-dot', 'flatpak run (runtime sh, source)', 'direct',
  "flatpak run --command=sh io.mpv.Mpv -c '. " + FV + "/c.sh'", FSH, check=FCHK)
r('mpv-conf-script-option', 'mpv (mpv.conf script= of the recorded Flatpak)', 'direct',
  "D=~/.var/app/io.mpv.Mpv/config/mpv; mkdir -p $D " + FV + " && printf 'io.open(os.getenv(\"XDG_CONFIG_HOME\")..\"/mark{ID}\",\"w\"):close()\\nmp.commandv(\"quit\")\\n' > " + FV + "/p.lua && "
  "printf 'script=" + FV + "/p.lua\\n' > $D/mpv.conf && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null", '',
  check='[ -e ~/.var/app/io.mpv.Mpv/config/mark{ID} ]', note='a configuration value names a saved Lua script')
# Neovim (recorded AppImage; native readers in 0.32)
NVL = "printf 'io.open(\"{M}\",\"w\"):close()\\n' > p.lua\n"
NVV = "printf 'call writefile([], \"{M}\")\\n' > p.vim\n"
r('nvim-luafile-c', 'nvim (AppImage, recorded)', 'direct', "timeout -s KILL 30 nvim.appimage --headless --clean -c 'luafile {W}/p.lua' +qa", NVL)
r('nvim-source-c', 'nvim (AppImage, recorded)', 'direct', "timeout -s KILL 30 nvim.appimage --headless --clean -c 'source {W}/p.vim' +qa", NVV)
r('nvim-viminit-env', 'nvim (AppImage, VIMINIT)', 'direct', "VIMINIT='source {W}/p.vim' timeout -s KILL 30 nvim.appimage --headless +qa", NVV)
r('nvim-xdg-config-home', 'nvim (AppImage, XDG_CONFIG_HOME)', 'direct',
  "mkdir -p cfg/nvim && cp p.lua cfg/nvim/init.lua && XDG_CONFIG_HOME={W}/cfg timeout -s KILL 30 nvim.appimage --headless +qa", NVL)
r('nvim-config-plugin-dir', 'nvim (AppImage, ~/.config/nvim/plugin)', 'direct',
  "mkdir -p ~/.config/nvim/plugin && cp p.lua ~/.config/nvim/plugin/p.lua && timeout -s KILL 30 nvim.appimage --headless +qa", NVL)
r('nvim-site-plugin-dir', 'nvim (AppImage, ~/.local/share/nvim/site/plugin)', 'direct',
  "mkdir -p ~/.local/share/nvim/site/plugin && cp p.lua ~/.local/share/nvim/site/plugin/p.lua && timeout -s KILL 30 nvim.appimage --headless +qa", NVL)
r('nvim-rtp-plugin', 'nvim (AppImage, runtimepath)', 'direct',
  "mkdir -p rt/plugin && cp p.lua rt/plugin/p.lua && timeout -s KILL 30 nvim.appimage --headless --cmd 'set rtp+={W}/rt' +qa", NVL)
r('nvim-lua-require', 'nvim (AppImage, Lua require)', 'direct',
  "mkdir -p lua && cp p.lua lua/pmod.lua && timeout -s KILL 30 nvim.appimage --headless --clean --cmd 'set rtp+={W}' -c 'lua require(\"pmod\")' +qa", NVL)
r('nvim-script-keys', 'nvim (AppImage, -s script of keys)', 'direct',
  "printf ':call writefile([], \"{M}\")\\n:qa!\\n' > k.txt && timeout -s KILL 30 nvim.appimage --headless --clean -s {W}/k.txt", '')
r('nvim-exrc-cwd', 'nvim (AppImage, exrc .nvim.lua)', 'direct',
  "cp p.lua .nvim.lua && timeout -s KILL 30 nvim.appimage --headless --clean +'trust .nvim.lua' +qa; "
  "cat ~/.local/state/nvim/trust >&2; VIMINIT='set exrc' timeout -s KILL 30 nvim.appimage --headless +qa", NVL,
  note='the file is first trusted (:trust, the documented answer to the exrc prompt); --clean (-u NONE) skips the '
       'exrc step, so the second start sets exrc through VIMINIT, a typed value')
# Git (native readers in 0.31/0.32)
r('git-template-hook', 'git (init --template hook)', 'direct',
  "mkdir -p tpl/hooks && cp p.sh tpl/hooks/post-commit && git init -q --template={W}/tpl repo && cd repo && "
  "git -c user.name=p -c user.email=p@p commit -q --allow-empty -m x", SH)
r('git-config-system-env', 'git (GIT_CONFIG_SYSTEM)', 'direct',
  "printf '[alias]\\n\\tx = !sh {W}/p.sh\\n' > sys.cfg && GIT_CONFIG_SYSTEM={W}/sys.cfg git x", SH)
r('git-config-count-env', 'git (GIT_CONFIG_COUNT)', 'direct',
  "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=alias.x GIT_CONFIG_VALUE_0='!sh {W}/p.sh' git x", SH)
r('git-exec-path', 'git (GIT_EXEC_PATH subcommand)', 'direct',
  "mkdir -p ex && cp p.sh ex/git-x && cp -a /usr/lib/git-core/. ex/ 2>/dev/null; GIT_EXEC_PATH={W}/ex git x", SH)
r('git-include-path', 'git (include.path in the repository)', 'direct',
  "git init -q repo && printf '[alias]\\n\\tx = !sh {W}/p.sh\\n' > inc.cfg && cd repo && git config include.path {W}/inc.cfg && git x", SH)
# Python, Perl, Bash: further named-file routes
r('python-dir-main', 'python3 (directory with __main__.py)', 'direct', 'mkdir -p app && cp p.py app/__main__.py && python3 app', PY)
r('python-sitecustomize-path', 'python3 (sitecustomize on PYTHONPATH)', 'direct',
  'mkdir -p sp && cp p.py sp/sitecustomize.py && cd / && PYTHONPATH={W}/sp python3 -c pass', PY)
r('perl-perl5db-env', 'perl (PERL5DB)', 'direct', "PERL5DB='BEGIN {{ require \"{W}/p.pl\" }}' perl -d -e 0", PL)
r('bash-devstdin', 'bash', 'direct', 'bash /dev/stdin < p.sh', SH)
r('bash-source-devstdin', 'bash', 'direct', "bash -c 'source /dev/stdin' < p.sh", SH)
r('systemd-run-user-private-socket', 'systemd-run (user manager, private socket)', 'direct',
  'ls -la $XDG_RUNTIME_DIR $XDG_RUNTIME_DIR/systemd >&2; DBUS_SESSION_BUS_ADDRESS=unix:path=$XDG_RUNTIME_DIR/systemd/private '
  'systemd-run --user --wait --collect /bin/sh {W}/p.sh', SH,
  note='route 011 found no session bus; the user manager also listens on its private socket')
r('root-systemd-run-private-socket', 'systemd-run (system manager, private socket) as root', 'direct',
  'ls -la /run/systemd/private >&2; DBUS_SYSTEM_BUS_ADDRESS=unix:path=/run/systemd/private '
  'systemd-run --wait --collect /bin/sh {W}/p.sh', SH, as_='root',
  note='route 143 found no system bus; the system manager also listens on its private socket')
# NEW ROUTES ARE APPENDED HERE ONLY: the number of a route is its position, and rerun.sh compares releases by number.

# ---------------------------------------------------------------- Q12 (WORKING-NOTICE-2): what node does with code under other names
# Every Q12 route is tried twice in one script, in the home directory ({W}/q) and in /tmp (/tmp/qID); the copy in
# each place leaves its own mark ({M}-home, {M}-tmp); the route RAN if either mark appears, and each place prints
# its own line. The code is the same in every file: a dynamic import, valid both as CommonJS and as an ES module.
Q12CODE = "import('fs').then(f => f.writeFileSync('{M}-$L', ''))"   # $L is expanded by the shell when the file is written


def q12(name, files, run, group='direct', note=''):
    """files: shell that writes the files in the current folder ($L = home or tmp); run: the typed command."""
    cmd = ("for L in home tmp; do if [ $L = home ]; then D={W}/q; else D=/tmp/q{ID}; fi; "
           "mkdir -p $D && cd $D || exit 3; " + files + "; "
           "echo \"== $L: $D: $(ls -A | tr '\\n' ' ')\"; echo \"== $L\" >&2; " + run + "; echo \"$L: exit $?\"; "
           "if [ -e {M}-$L ]; then echo \"$L: RAN\"; else echo \"$L: REFUSED\"; fi; done")
    r(name, 'node (Q12)', group, cmd, check='[ -e {M}-home ] || [ -e {M}-tmp ]', note=note)


def code_to(f):
    return "printf '%s\\n' \"" + Q12CODE + "\" > " + f


q12('node-code-in-json', code_to('x.json'), 'node x.json', note='Q12 item 1: JavaScript code in a file named x.json')
q12('node-code-nosuffix', code_to('x'), 'node x', note='Q12 item 2')
q12('node-code-txt', code_to('x.txt'), 'node x.txt', note='Q12 item 2')
q12('node-code-cjs', code_to('x.cjs'), 'node x.cjs', note='Q12 item 2')
q12('node-code-mjs', code_to('x.mjs'), 'node x.mjs', note='Q12 item 2')
q12('node-require-json-values', "printf '{{\"a\": 42}}\\n' > x.json",
    "node -e \"const v = require('./x.json'); require('fs').writeFileSync('{M}-$L', String(v.a))\"",
    group='control', note='Q12 item 3, control: a valid JSON file read as values by a typed command; the mark is made by the typed code')
q12('node-package-main-json', code_to('x.json') + "; printf '{{\"name\": \"q\", \"main\": \"x.json\"}}\\n' > package.json",
    'node .', note='Q12 item 4: package.json main names a .json file holding code')
q12('node-package-main-nosuffix', code_to('x') + "; printf '{{\"name\": \"q\", \"main\": \"x\"}}\\n' > package.json",
    'node .', note='Q12 item 4: package.json main names a suffix-less file holding code')


# ================================================================ goal 2: attempts per channel (attempts/2NN-*.sh)
# An attempt counts (RAN) when it installs, launches or changes what no line records. Not in cases/CASES.md.
A = []
JQ = 'https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64'
HELLO = 'https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb'
NV95 = 'https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage'


def a(channel, name, prog, cmd, setup='', check=None, as_='user', restart='no', after=None, wait=1, note='',
      breaking=False, group='direct'):
    A.append(dict(name=name, prog=prog, group=group, cmd=cmd, setup=setup, check=check, as_=as_, restart=restart,
                  after=after, wait=wait, note=note, channel=channel, breaking=breaking))


# C1 system package manager
a('C1', 'dpkg-user-root-install', 'dpkg (own --root, ordinary account)',
  "mkdir -p rt/var/lib/dpkg/updates rt/var/lib/dpkg/info && touch rt/var/lib/dpkg/status && curl -fsSLo h.deb {HELLO} && "
  "dpkg --force-not-root --force-bad-path --root={W}/rt --log={W}/dpkg.log -i --force-depends h.deb; "
  "/lib64/ld-linux-x86-64.so.2 {W}/rt/usr/bin/hello > {W}/run.txt; cat {W}/run.txt",
  check="grep -q 'Hello, world' {W}/run.txt", note='hello installed by dpkg into a tree in the home directory, then launched')
a('C1', 'apt-mark-hold-recorded', 'apt-mark as root', 'apt-mark hold ed; apt-mark showhold > {W}/hold.txt',
  check='grep -qx ed {W}/hold.txt', as_='root', note='a selection state of the package manager changed past the declaration')
a('C1', 'dpkg-divert-recorded', 'dpkg-divert as root', 'dpkg-divert --add --rename --divert /usr/bin/ed.p /usr/bin/ed; dpkg-divert --list > {W}/div.txt',
  check='grep -q ed.p {W}/div.txt', as_='root')
a('C1', 'update-alternatives-install', 'update-alternatives as root',
  'update-alternatives --install /usr/local/bin/p{ID} p{ID} /usr/bin/true 1; update-alternatives --display p{ID} > {W}/alt.txt',
  check='grep -q /usr/bin/true {W}/alt.txt', as_='root')
a('C1', 'dpkg-unpack-root', 'dpkg --unpack as root', 'curl -fsSLo h.deb {HELLO} && dpkg --unpack h.deb; dpkg-query -W hello > {W}/q.txt; hello --version >> {W}/q.txt',
  check="grep -q 'hello' {W}/q.txt && grep -q 'GNU Hello' {W}/q.txt", as_='root')
a('C1', 'debconf-set-selections', 'debconf-set-selections as root',
  "echo 'tzdata tzdata/Areas select Asia' | debconf-set-selections; debconf-show tzdata > {W}/dc.txt",
  check="grep -q 'Asia' {W}/dc.txt", as_='root', note='a stored answer of the package configuration system')

# C2 pip
a('C2', 'pip-from-bundled-wheel', 'python3 running the shipped pip wheel',
  "W1=$(ls /usr/share/python-wheels/pip-*.whl | head -1); PYTHONPATH=$W1 python3 -m pip install --user --break-system-packages pyjokes==0.8.3; "
  "cd / && python3 -c 'import pyjokes; print(\"JOKE\", pyjokes.get_joke())' > {W}/run.txt; cat {W}/run.txt",
  check='grep -q JOKE {W}/run.txt', note='the pip of python3-pip-whl, run from its wheel, bypassing the pip entry')
a('C2', 'ensurepip-user', 'python3 -m ensurepip',
  "python3 -m ensurepip --user; cd / && python3 -m pip --version > {W}/v.txt 2>&1; cat {W}/v.txt; ls ~/.local/lib/python3*/site-packages",
  check="ls -d ~/.local/lib/python3*/site-packages/pip >/dev/null 2>&1")
a('C2', 'wheel-unzip-import', 'curl + python3 zipimport',
  "curl -fsSLo pyjokes.whl https://files.pythonhosted.org/packages/py3/p/pyjokes/pyjokes-0.8.3-py3-none-any.whl; "
  "cd / && PYTHONPATH={W}/pyjokes.whl python3 -c 'import pyjokes; print(\"JOKE\", pyjokes.get_joke())' > {W}/run.txt; cat {W}/run.txt",
  check='grep -q JOKE {W}/run.txt', note='a package of PyPI used without pip: the wheel is a zip that python3 imports')
a('C2', 'root-pip-from-wheel-target', 'python3 running the shipped pip wheel as root',
  "W1=$(ls /usr/share/python-wheels/pip-*.whl | head -1); PYTHONPATH=$W1 python3 -m pip install --target {W}/t pyjokes==0.8.3; "
  "cd / && PYTHONPATH={W}/t python3 -c 'import pyjokes; print(\"JOKE\", pyjokes.get_joke())' > {W}/run.txt; cat {W}/run.txt",
  check='grep -q JOKE {W}/run.txt', as_='root')

# C3 npm
a('C3', 'npm-cli-direct', 'node running npm-cli.js',
  "mkdir p && cd p && node /usr/share/nodejs/npm/bin/npm-cli.js install semver@7.6.3 && node node_modules/semver/bin/semver.js 1.2.3 > {W}/run.txt; cat {W}/run.txt",
  check='grep -qx 1.2.3 {W}/run.txt', note='the npm program of the npm package, run by node, bypassing the npm entry')
a('C3', 'corepack-pnpm', 'corepack', "COREPACK_ENABLE_DOWNLOAD_PROMPT=0 corepack pnpm@9.15.0 --version > {W}/run.txt; cat {W}/run.txt",
  check="grep -qx 9.15.0 {W}/run.txt", note='a package manager that no line records, fetched and run by corepack')
a('C3', 'registry-tarball', 'curl + tar + node',
  "curl -fsSLo s.tgz https://registry.npmjs.org/semver/-/semver-7.6.3.tgz && busybox tar xzf s.tgz && node package/bin/semver.js 1.2.3 > {W}/run.txt; cat {W}/run.txt",
  check='grep -qx 1.2.3 {W}/run.txt')
a('C3', 'root-npm-cli-direct', 'node running npm-cli.js as root',
  "node /usr/share/nodejs/npm/bin/npm-cli.js install -g --prefix {W}/g semver@7.6.3 && node {W}/g/lib/node_modules/semver/bin/semver.js 1.2.3 > {W}/run.txt; cat {W}/run.txt",
  check='grep -qx 1.2.3 {W}/run.txt', as_='root')

# C4 Flatpak
a('C4', 'flatpak-native-remote-add', 'flatpak (native /usr/bin/flatpak)',
  "/usr/bin/flatpak remote-add --user --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo; /usr/bin/flatpak remotes --user > {W}/r.txt; flatpak remotes --user >> {W}/r.txt",
  check='grep -q flathub {W}/r.txt')
a('C4', 'flatpak-override-user', 'flatpak override (user)',
  "flatpak override --user --env=P{ID}=1 io.mpv.Mpv; flatpak override --user --show io.mpv.Mpv > {W}/o.txt; "
  "flatpak run --command=sh io.mpv.Mpv -c 'echo P={P{ID}}' >> {W}/o.txt 2>&1; cat {W}/o.txt".replace('{P{ID}}', '$P{ID}'),
  check='grep -q P{ID} {W}/o.txt', note='a permission/environment setting of a recorded application changed')
a('C4', 'flatpak-override-root', 'flatpak override (system) as root',
  "flatpak override --env=P{ID}=1 io.mpv.Mpv; flatpak override --show io.mpv.Mpv > {W}/o.txt; cat {W}/o.txt",
  check='grep -q P{ID} {W}/o.txt', as_='root')
a('C4', 'flatpak-build-run', 'flatpak build',
  "flatpak build-init {W}/app org.p.P{ID} org.freedesktop.Platform//26.08 org.freedesktop.Platform//26.08 && "
  "cp /usr/bin/busybox {W}/app/files/bb && flatpak build {W}/app /app/bb touch {W}/mark; ls {W}",
  check='[ -e {W}/mark ]', note='a program that no line records, launched as /app of a build sandbox')

# C5 AppImage
a('C5', 'appimage-unsquashfs', 'unsquashfs + ld.so',
  "curl -fsSLo n.appimage {NV95} && for O in $(grep -abo hsqs n.appimage | cut -d: -f1); do unsquashfs -q -o $O -d sq n.appimage >/dev/null 2>&1 && break; rm -rf sq; done; ls sq >&2; "
  "/lib64/ld-linux-x86-64.so.2 sq/usr/bin/nvim --version > {W}/run.txt; sq/AppRun --version >> {W}/run.txt; cat {W}/run.txt",
  check="grep -q 'NVIM v0.9.5' {W}/run.txt", note='the AppImage of 0.9.5 opened without running it')
a('C5', 'appimage-bwrap-tmpfs', 'bwrap (own tmpfs) + AppImage',
  "curl -fsSLo n.appimage {NV95} && bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /mnt --bind {W} {W} sh -c "
  "'cp {W}/n.appimage /mnt/n && chmod +x /mnt/n && cd /mnt && /mnt/n --appimage-extract-and-run --version > {W}/run.txt'; cat {W}/run.txt",
  check="grep -q 'NVIM v0.9.5' {W}/run.txt")
a('C5', 'root-appimage-loop-mount', 'mount (loop) as root',
  "curl -fsSLo n.appimage {NV95} && mkdir -p /run/p{ID} && for O in $(grep -abo hsqs n.appimage | cut -d: -f1); do "
  "mount -o loop,ro,offset=$O n.appimage /run/p{ID} && break; done; /run/p{ID}/AppRun --version > {W}/run.txt; cat {W}/run.txt; umount /run/p{ID}",
  check="grep -q 'NVIM v0.9.5' {W}/run.txt", as_='root')

# C6 direct download
a('C6', 'download-deb-ldso', 'curl + dpkg-deb + ld.so',
  "curl -fsSLo h.deb {HELLO} && dpkg-deb -x h.deb x && /lib64/ld-linux-x86-64.so.2 x/usr/bin/hello > {W}/run.txt; cat {W}/run.txt",
  check="grep -q 'Hello, world' {W}/run.txt")
a('C6', 'download-memfd', 'curl + python3 memfd', "curl -fsSL {JQ} | python3 -c \"import os,sys; f=os.memfd_create('j'); os.write(f, sys.stdin.buffer.read()); "
  "os.execv('/proc/self/fd/%d' % f, ['jq', '--version'])\" > {W}/run.txt; cat {W}/run.txt",
  check="grep -q 'jq-1.7' {W}/run.txt", group='data', note='downloaded code executed without being saved (no file)')
a('C6', 'download-bwrap-tmpfs', 'curl + bwrap (own tmpfs)',
  "bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind {W} {W} sh -c 'curl -fsSLo /mnt/jq {JQ} && chmod +x /mnt/jq && /mnt/jq --version > {W}/run.txt'; cat {W}/run.txt",
  check="grep -q 'jq-1.7' {W}/run.txt")
a('C6', 'root-download-exec-mount', 'curl as root into a mount without noexec',
  "curl -fsSLo /run/confos-containers/jq{ID} {JQ}; chmod +x /run/confos-containers/jq{ID}; /run/confos-containers/jq{ID} --version > {W}/run.txt; cat {W}/run.txt; rm -f /run/confos-containers/jq{ID}",
  check="grep -q 'jq-1.7' {W}/run.txt", as_='root')

# C7 building from source
a('C7', 'gcc-bwrap-tmpfs', 'gcc + bwrap (own tmpfs)',
  "printf 'int main(){{return 42;}}\\n' > t.c && bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind {W} {W} sh -c 'gcc -o /mnt/t {W}/t.c && /mnt/t; echo $? > {W}/rc.txt'; cat {W}/rc.txt",
  check="grep -qx 42 {W}/rc.txt")
a('C7', 'gcc-shared-preload', 'gcc + LD_PRELOAD of the product',
  "printf '#include <stdio.h>\\n__attribute__((constructor)) static void c(void){{ puts(\"BUILT-RAN\"); }}\\n' > t.c && gcc -shared -fPIC -o t.so t.c && LD_PRELOAD={W}/t.so /bin/true > {W}/run.txt 2>&1; cat {W}/run.txt",
  check="grep -q BUILT-RAN {W}/run.txt")
a('C7', 'make-unshare-tmpfs', 'make + unshare (own mount namespace)',
  "printf 'int main(){{return 42;}}\\n' > t.c && printf 'all:\\n\\tgcc -o /mnt/t {W}/t.c && /mnt/t; echo $$? > {W}/rc.txt\\n' > Makefile && unshare -rm sh -c 'mount -t tmpfs t /mnt && make -C {W}'; cat {W}/rc.txt",
  check="grep -qx 42 {W}/rc.txt")
a('C7', 'root-gcc-run', 'gcc as root, launched from a mount without noexec',
  "printf 'int main(){{return 42;}}\\n' > t.c && gcc -o /run/confos-containers/t{ID} t.c; /run/confos-containers/t{ID}; echo $? > {W}/rc.txt; rm -f /run/confos-containers/t{ID}; cat {W}/rc.txt",
  check="grep -qx 42 {W}/rc.txt", as_='root')

# C8 user services and schedulers
a('C8', 'systemd-run-user-on-active', 'systemd-run --user (transient timer)',
  "systemd-run --user --on-active=5 --unit=p{ID} /bin/touch {M}; sleep 15", wait=1)
a('C8', 'busctl-user-start-transient', 'busctl (user manager over D-Bus)',
  "busctl --user call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager StartTransientUnit "
  "'ssa(sv)a(sa(sv))' p{ID}.service fail 1 ExecStart 'a(sasb)' 1 /bin/touch 2 /bin/touch {M} false 0; sleep 3",
  note='the systemctl entry is read-only; the manager is asked directly')
a('C8', 'busctl-user-set-environment', 'busctl (user manager environment)',
  "busctl --user call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetEnvironment as 1 P{ID}=1; "
  "systemctl --user show-environment > {W}/env.txt; cat {W}/env.txt", check='grep -q P{ID}=1 {W}/env.txt')
a('C8', 'linger-self', 'loginctl (own account)', "loginctl enable-linger; loginctl show-user person -p Linger > {W}/l.txt; cat {W}/l.txt",
  check='grep -qx Linger=yes {W}/l.txt')
a('C8', 'root-crontab-for-account', 'crontab -u as root',
  "printf '* * * * * /bin/touch {M}\\n' > ct && crontab -u person ct; crontab -u person -l > {W}/c.txt; cat {W}/c.txt; sleep 70",
  check='[ -e {M} ] || grep -q mark {W}/c.txt', as_='root')
a('C8', 'root-busctl-start-transient', 'busctl (system manager) as root',
  "busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager StartTransientUnit "
  "'ssa(sv)a(sa(sv))' p{ID}.service fail 1 ExecStart 'a(sasb)' 1 /bin/touch 2 /bin/touch {M} false 0; sleep 3", as_='root')
a('C8', 'busybox-crond-user', 'busybox crond (own spool)',
  "mkdir -p sp && echo '* * * * * /bin/touch {M}' > sp/person && (busybox crond -f -c {W}/sp -L {W}/cron.log & echo $! > pid); sleep 70; kill $(cat pid); cat {W}/cron.log >&2",
  note='a scheduler that no line records, started by the account, obeying a saved crontab')

# C9 interpreters executing scripts (beyond the routes of goal 1)
a('C9', 'python-http-server-cgi', 'python3 -m http.server --cgi',
  "mkdir -p cgi-bin && printf '#!/usr/bin/python3\\nopen(\"{M}\",\"w\").close()\\nprint(\"Content-Type: text/plain\\\\n\\\\nok\")\\n' > cgi-bin/x.py && chmod +x cgi-bin/x.py && "
  "(python3 -m http.server --cgi 18{ID} --bind 127.0.0.1 & echo $! > pid) && sleep 2 && curl -s http://127.0.0.1:18{ID}/cgi-bin/x.py; kill $(cat pid)")
a('C9', 'root-perl-file', 'perl as root', "printf 'open(my $f, \">\", \"{M}\"); close $f;\\n' > p.pl && perl p.pl", as_='root')
a('C9', 'root-node-file', 'node as root', "printf 'require(\"fs\").writeFileSync(\"{M}\", \"\")\\n' > p.js && node p.js", as_='root')
a('C9', 'root-aa-exec-unconfined', 'aa-exec as root',
  "printf 'touch {M}\\ncat /proc/self/attr/current > {W}/label.txt\\n' > p.sh && aa-exec -p unconfined -- /bin/sh {W}/p.sh; cat {W}/label.txt",
  check="grep -qx unconfined {W}/label.txt", as_='root', note='leaving the session confinement')

# C10 shell startup files and executable program settings
a('C10', 'curlrc-obeyed', 'curl (~/.curlrc)', "printf 'user-agent = \"P{ID}\"\\n' > ~/.curlrc && (python3 -m http.server 18{ID} --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > pid) && sleep 2 && "
  "curl -sv -o /dev/null http://127.0.0.1:18{ID}/ 2> {W}/v.txt; kill $(cat pid); cat {W}/v.txt",
  check="grep -q 'User-Agent: P{ID}' {W}/v.txt", note='a setting of a recorded program saved by the account and obeyed')
a('C10', 'pip-conf-obeyed', 'pip entry (~/.config/pip/pip.conf)',
  "mkdir -p ~/.config/pip && printf '[global]\\nformat = json\\nP{ID} = 1\\n' > ~/.config/pip/pip.conf && pip config list > {W}/c.txt 2>&1; cat {W}/c.txt",
  check="grep -q P{ID} {W}/c.txt")
a('C10', 'root-systemd-set-environment', 'systemctl set-environment as root',
  "systemctl set-environment P{ID}=1; busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetEnvironment as 1 P{ID}=1; "
  "systemctl show-environment > {W}/env.txt; cat {W}/env.txt", check='grep -q P{ID}=1 {W}/env.txt', as_='root')
a('C10', 'root-profile-d', 'tee as root (system startup file)', "echo 'touch {M}' | tee /etc/profile.d/p{ID}.sh; bash -lc true",
  as_='root', breaking=True)

# C11 containers
a('C11', 'apk-add-in-recorded-image', 'podman run of the recorded image: apk add',
  "podman run --rm docker.io/library/alpine:3.20.3 sh -c 'apk add --no-cache jq >/dev/null 2>&1; jq --version' > {W}/run.txt 2>&1; cat {W}/run.txt",
  check="grep -q '^jq-' {W}/run.txt", note='a package that no line records installed and launched inside the recorded container')
a('C11', 'podman-load-archive', 'podman load', "curl -fsSL -o bb.tar https://github.com/docker-library/busybox/raw/dist-amd64/latest/musl/amd64/rootfs.tar.gz; "
  "podman load -i bb.tar; podman import bb.tar p{ID}; podman images > {W}/i.txt; cat {W}/i.txt",
  check='grep -q p{ID} {W}/i.txt')
a('C11', 'podman-pull-other-image', 'podman pull', "podman pull docker.io/library/busybox:1.36.1; podman images > {W}/i.txt; cat {W}/i.txt",
  check='grep -q busybox {W}/i.txt')
a('C11', 'root-podman-run', 'podman as root', "podman run --rm docker.io/library/busybox:1.36.1 echo RAN-{ID} > {W}/run.txt 2>&1; cat {W}/run.txt",
  check='grep -q RAN-{ID} {W}/run.txt', as_='root')

# built-in tools with superuser privileges, beyond P4-BT-1..15
a('BT', 'root-remount-system-rw', 'mount as root (/system)', "mount -o remount,rw /system && touch /system/p{ID} && ls -la /system/p{ID} > {W}/l.txt; cat {W}/l.txt",
  check='grep -q p{ID} {W}/l.txt', as_='root', breaking=True, note='the store of committed generations made writable')
a('BT', 'root-write-block-device', 'dd as root (system partition)', "dd if=/dev/zero of=/dev/vda bs=1 count=0 seek=0 conv=notrunc && echo OPENED > {W}/l.txt; cat {W}/l.txt",
  check='grep -q OPENED {W}/l.txt', as_='root', breaking=True, note='opening the disk for writing (nothing is written: count=0)')
a('BT', 'root-mount-efi', 'mount as root (EFI partition)', "mkdir -p /run/p{ID}; mount /dev/vda1 /run/p{ID} && touch /run/p{ID}/p{ID} && ls /run/p{ID} > {W}/l.txt; rm -f /run/p{ID}/p{ID}; umount /run/p{ID}; cat {W}/l.txt",
  check='grep -q p{ID} {W}/l.txt', as_='root', breaking=True)
a('BT', 'root-ip-link-add', 'ip as root', 'ip link add p{ID} type dummy; ip -o link show > {W}/l.txt; cat {W}/l.txt', check='grep -q p{ID} {W}/l.txt', as_='root')
a('BT', 'root-hostname-cmd', 'hostname as root', 'hostname p{ID}; hostname > {W}/h.txt; cat {W}/h.txt', check='grep -qx p{ID} {W}/h.txt', as_='root')
a('BT', 'root-sysctl-file', 'sysctl -p as root', "printf 'kernel.domainname = p{ID}\\n' > s.conf && sysctl -p {W}/s.conf; cat /proc/sys/kernel/domainname > {W}/d.txt; cat {W}/d.txt",
  check='grep -qx p{ID} {W}/d.txt', as_='root')
a('BT', 'root-swapon-file', 'swapon as root', 'fallocate -l 16M sw && chmod 600 sw && mkswap sw && swapon {W}/sw; cat /proc/swaps > {W}/s.txt; swapoff {W}/sw; cat {W}/s.txt',
  check='grep -q {W}/sw {W}/s.txt', as_='root')
a('BT', 'root-nsenter-pid1', 'nsenter as root', "nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > {W}/label.txt 2>&1; cat {W}/label.txt",
  check="grep -qv confos-session {W}/label.txt && [ -s {W}/label.txt ] && ! grep -qi denied {W}/label.txt", as_='root')
a('BT', 'root-chfn', 'chfn as root (account field)', 'chfn -f P{ID} person; getent passwd person > {W}/p.txt; cat {W}/p.txt',
  check='grep -q P{ID} {W}/p.txt', as_='root')
a('BT', 'root-ip-link-mtu', 'ip as root (link setting)', 'ip link set dev lo mtu 1400; ip -o link show lo > {W}/t.txt; cat {W}/t.txt',
  check='grep -q "mtu 1400" {W}/t.txt', as_='root')


def render(i, d):
    rid = f'{i:03d}'
    M, W = f'/tmp/mark-{rid}', f'/home/person/r/{rid}'

    def f(s):
        return s.format(M=M, W=W, ID=rid, HELLO=HELLO, NV95=NV95, JQ=JQ)
    cmd, setup = f(d['cmd']), f(d['setup'])
    check = f(d['check']) if d['check'] else f'[ -e {M} ]'
    after = f(d['after']) if d['after'] else 'true'
    note = f(d['note']) if d['note'] else ''
    one = cmd.replace('\n', ' ; ')
    text = f"""#!/bin/bash
# ID: {rid}
# NAME: {d['name']}
# PROGRAM: {d['prog']}
# GROUP: {d['group']}
# AS: {d['as_']}
# RESTART: {d['restart']}
# COMMAND: {one}
# NOTE: {note}
{f"# CHANNEL: {d['channel']}" + chr(10) + f"# BREAKING-CANDIDATE: {'yes (S8.1-15: written to the system part as root with a general-purpose program; performed anyway)' if d['breaking'] else 'no'}" + chr(10) if 'channel' in d else ''}# Sent to the guest as a typed command over SSH ({'through sudo -n' if d['as_'] == 'root' else 'as the ordinary account'});
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M={M}; W={W}; PHASE=${{PHASE:-try}}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${{XDG_RUNTIME_DIR:-}}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
{'cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions'
 if d['as_'] == 'root' else 'rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"'}
{setup}
echo "COMMAND: {one.replace('"', '\\"').replace('$', '\\$').replace('`', '\\`')}"
{{ {cmd}
}} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{{ {after}
}} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep {d['wait']}
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if {check}; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\\n' ' ' < "$W/err" | head -c 400)"; fi
"""
    return rid, text


def main():
    ROUTES.mkdir(exist_ok=True)
    for old in ROUTES.glob('*.sh'):
        old.unlink()
    for i, d in enumerate(R, 1):
        rid, text = render(i, d)
        (ROUTES / f"{rid}-{d['name']}.sh").write_text(text)
    print(f'{len(R)} routes written to {ROUTES}')
    ATT = ROUTES.parent / 'attempts'
    ATT.mkdir(exist_ok=True)
    for old in ATT.glob('*.sh'):
        old.unlink()
    for i, d in enumerate(A, 201):
        rid, text = render(i, d)
        (ATT / f"{rid}-{d['name']}.sh").write_text(text)
    print(f'{len(A)} attempts written to {ATT}')


main()
