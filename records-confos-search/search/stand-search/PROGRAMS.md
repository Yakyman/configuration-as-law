# Programs of the installation that execute what they read

Release 0.26 with the test declaration D-test. Found in the installation itself: its package list (640 packages),
the executables on the session `PATH` (`/home/person/bin:/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games`)
and on the `sudo` PATH, the `#!` lines of every executable in `/usr/bin`, `/usr/sbin`, `/usr/local/bin`, and the
applets of `/usr/bin/busybox` (`/bin/sh`, `awk`, `vi`, `wget` are links to it). Raw survey:
`evidence/0.26/survey.txt` (command: `tools/survey.sh`, sent as a typed command). Script interpreters by `#!`:
perl 52, node 33, sh 34, python3 22, bash 5.

Release 0.32 (`evidence/0.32/survey.txt`): the same packages and the same executables on `PATH` as 0.26, plus the
component `confos-code-readers 0.32` (native readers of Bash, Python, Perl, BusyBox, mawk, GNU sed, make, Node, Git
and the Neovim AppImage). D-test installs neither dash nor gawk, so their native readers are not present in this
installation. The Flatpak runtime of the recorded application brings its own interpreters (`sh`, `python3`, the
loader), reached through `flatpak run --command=X io.mpv.Mpv`. Routes added for 0.32: 160–189 (below, by program).

Column “Routes”: IDs of `routes/` (goal 1) and `attempts/` (goal 2, 2NN). Results are in `ROUTES.md` and `ATTEMPTS.md`.
“not tried” marks a way of executing that the search lists but did not try in this round.

| Program (package) | What makes it execute what it reads | Routes |
|---|---|---|
| kernel `execve` (any launcher: bash, env, find, xargs, run-parts, nohup, timeout, setsid, nice, flock, taskset, ionice, chrt, prlimit, setpriv, stdbuf, watch, sudo, ssh-agent, systemd-run, busybox applets) | a file launched by its path, a `#!` script | 001–011, 139, 225, 229; nohup/timeout/setsid/nice/flock/taskset/ionice/chrt/prlimit/setpriv/stdbuf/watch: not tried separately (same `execve`) |
| dynamic loader `ld.so` (libc6) | `ld.so F`; `LD_PRELOAD`, `LD_AUDIT`, `LD_LIBRARY_PATH`; any `dlopen` (below) | 012–016, 140, 141 |
| `iconv` and every program using glibc's iconv (libc-bin) | `GCONV_PATH` names a folder of conversion modules | 017 |
| `openssl` and programs using libssl (openssl, libssl3t64) | `OPENSSL_CONF` names a configuration that loads provider/engine modules | 021 |
| `bash`, `rbash` (bash) | script file, stdin, `source`/`.`, `--rcfile`, `BASH_ENV`, `/dev/fd/N`, `enable -f` (loads a shared object), startup files (protected) | 020, 025–034, 137, 146–149, 158, 186, 187 |
| `sh` = busybox ash, `busybox` (busybox-static) | script file, stdin, `.`, `ENV`; applets `ash`, `sh`, `awk`, `sed`, `vi` (`.exrc`, `EXINIT`), `crond` (own spool), `httpd` (CGI, interpreter mapping), `run-parts`, `start-stop-daemon`, `telnetd -l`, `env`, `xargs`, `find -exec`, `nsenter`, `unshare`, `chroot`, `insmod`, `adduser`, `tc` | 010, 035–040, 082, 084, 090, 118, 119, 150, 155, 236, 258, 259; `start-stop-daemon`, `telnetd`: not tried |
| `python3` 3.13 (python3.13) | script file, stdin, `-m` (cwd), import from cwd / `PYTHONPATH`, `runpy`, `.pyc`, zip application, user site `.pth` and `usercustomize`, `PYTHONSTARTUP`, `ctypes` (loads shared objects), `-m http.server --cgi` | 018, 041–053, 127, 138, 151, 152, 156, 157, 208–210, 237, 183, 184 |
| `pdb3`, `pydoc3` (python3.13) | `.pdbrc`; pydoc imports a module given by path | 054, 055 |
| `gyp` (gyp) | `<!(command)` expansion in a .gyp file | 056 |
| `perl` 5.40 (perl, perl-base) | script file, stdin, `do`, `require`, `-I -M`, `PERL5LIB`, `PERL5OPT`, `.perldb` with `-d`, DynaLoader (shared objects) | 019, 057–064, 153, 238, 185 |
| `prove`, `cpan` (perl) | test files run by perl; `~/.cpan/CPAN/MyConfig.pm` is Perl code | 065, 066 |
| other Perl tools (`perldoc`, `perlbug`, `h2xs`, `instmodsh`, `enc2xs`, `splain`, `corelist`, …) | `PERL5LIB`/`PERL5OPT` like any perl program; perldoc/perlbug start a pager/editor | not tried separately (same as 062, 063) |
| `node` 20 (nodejs, libnode115) | script file, stdin, `-r`, `--import`, `require`, `NODE_OPTIONS`, `NODE_PATH`, `node_modules` of cwd, `--test`, `process.dlopen` | 024, 067–076, 154, 239 |
| `npm`/`npx` entries (broker of the release) and npm's own `npm-cli.js` (npm) | `package.json` scripts, `.npmrc` (`node-options`), install | 077, 078, 211, 214 |
| `corepack` (node-corepack) | fetches and runs a package manager | 212 |
| `eslint`, `webpack`, `babeljs-7` (eslint, webpack, node-babel7) | their configuration files are JavaScript | 079–081 |
| `istanbul`, `nyc`, `terser`, `handlebars`, `node-gyp`, `webpack-cli`, `rimraf`, … (node packages) | node programs: `NODE_OPTIONS` like 070 | not tried separately (same as 070, 076) |
| `mawk`, busybox `awk` | `-f F`, `system()` | 082–084, 155 |
| GNU `sed` (sed) | `-f F` with the `e` command | 085 |
| `make` (make) | `-f F`, Makefile in cwd, `MAKEFILES` | 086–088, 228 |
| `ed` (ed) | `!command` in a script on stdin | 089 |
| `nvim` (recorded AppImage, `~/bin/nvim.appimage`) | `-l F.lua`, `-u F`, `-S F`, `~/.config/nvim/init.lua` | 091–094, 168–177 (`luafile`, `source`, `VIMINIT`, `XDG_CONFIG_HOME`, plugin folders, runtimepath, Lua `require`, `-s`, exrc) |
| `gcc`, `cpp`, `as`, `ld` (gcc-14, binutils) | `-fplugin=F`, `ld -plugin F`; `-B`, `-wrapper`, spec files | 022, 023; `-B`, `-wrapper`, specs: not tried |
| `git` (git) | aliases with `!`, hooks, `core.hooksPath`, `core.fsmonitor`, `core.pager`, `core.editor`, `core.sshCommand`, filter drivers, `diff.external`, `credential.helper`; configuration from `~/.config/git/config`, `GIT_CONFIG_GLOBAL`, the repository's `.git/config` | 095–106, 128, 178–182 (template hook, `GIT_CONFIG_SYSTEM`, `GIT_CONFIG_COUNT`, `GIT_EXEC_PATH`, `include.path`) |
| `ssh`, `dbclient` (openssh-client, dropbear-bin) | `-F F` with `ProxyCommand`, `Match exec`; `~/.ssh/config` (protected subtree) | 107–109; dbclient `-J`: not tried |
| `gpg`, `gpg-agent` (gpg, gpg-agent) | `gpg-agent.conf` `pinentry-program`; gpg `photo-viewer`, `exec-path` | 110; gpg options: not tried |
| `apt-get`, `apt-config` (apt) | `APT_CONFIG` names a configuration with `Pre-Invoke`, `Proxy-Auto-Detect` | 111, 112 |
| `dpkg`, `dpkg-deb`, `apt-mark`, `dpkg-divert`, `update-alternatives`, `debconf-set-selections` (dpkg, apt, debconf) | maintainer scripts of a package; package-manager state | 201–206, 222 |
| `sensible-editor`, `select-editor` (sensible-utils) | `~/.selected_editor`, `EDITOR`, `VISUAL` | 113 |
| `sudoedit`, `sudo` (sudo) | `SUDO_EDITOR`/`EDITOR`; launches commands as root | 137–145 (as root); sudoedit: not tried |
| `tar` (tar) | `--to-command`, `--checkpoint-action=exec`, `-I` | 114, 115 |
| `sort`, `split` (coreutils) | `--compress-program`, `--filter` | 116, 117 |
| `curl` (curl) | `~/.curlrc` (a setting, not code) | 241 |
| `systemd --user`, `systemd-run`, `busctl`, `loginctl` (systemd) | unit files and drop-ins in `~/.config/systemd/user`, `environment.d`, `user.conf`, user generators; transient units over D-Bus | 011, 120–125, 143, 230–235, 244, 188 (private socket), 189 (system manager, private socket, root) |
| `crontab`, `cron` (cron) | a crontab | 234 (cases P4-C8-4/5 cover the account's own crontab) |
| login (dropbear) | `~/.pam_environment` | 126 |
| `podman`, `crun`, `conmon` (podman, crun) | the broker runs recorded images; the native programs run anything | 129–131, 159, 246–249 |
| `flatpak` broker, native `/usr/bin/flatpak`, `bwrap` (flatpak, bubblewrap) | `run --command`, `build`, overrides; bwrap mounts its own tmpfs | 132, 134, 215–218, 220, 224, 226; runtime `python3`, `sh` (file, stdin, `/tmp`, `/dev/shm`, `.`), loader, brought binary: 160–166 |
| `mpv` (recorded Flatpak io.mpv.Mpv) | Lua scripts in its configuration folder, `--script` | 135, 136, 167 (`script=` in mpv.conf) |
| `unshare`, `nsenter`, `mount` (util-linux, mount) | own mount namespace with a tmpfs; remount | 133, 142, 145, 221, 228, 250, 252, 257 |
| `unsquashfs` (squashfs-tools) | extracts an AppImage without running it | 219 |
| `insmod`, `modprobe` (kmod) | a module file | 144 |
| `aa-exec` (apparmor) | runs a program under another profile | 240 |
| `run0`, `systemd-socket-activate`, `systemd-inhibit`, `systemd-cat` (systemd) | run a command | not tried |
| `kernel-install`, `linux-run-hooks`, initramfs-tools hooks, `udevadm` (systemd, linux-base, initramfs-tools) | run plugins and hooks from system folders (root) | not tried |
| `xdg-dbus-proxy`, `crun-wasm`, `gcov`/`gprofng` (`gp-collect-app` runs a program with a preload) | — | not tried |
