Replacements: host home paths, the host name and file ownership, and unrelated image-listing entries use plain placeholders.

STEPS: 7

# Three commands on a clean installation of NixOS 26.05: record

## Date, place, machines

- Date: 2026-12-01 UTC (2026-11-30 in US Central time, CST = UTC−6). First command on the host 01:41:14 UTC;
  steps 0–6 ran 01:42–01:52 UTC; cleaning ended 01:54 UTC. Every time in this record is UTC unless marked CST.
- Host: the home server (host name `[HOSTNAME]`) with 16 hardware threads and 62 GB of memory, `qemu-system-x86_64` with KVM (`/dev/kvm`).
  No `sudo` was used on the host; all files were written inside `~/VMs/p7-nixexp-1130/`.
- Virtual machines: QEMU with KVM, `-cpu host`, headless (`-display none`), driven only through a serial console
  (a UNIX socket of the host). Machines A, B, C, D and the old-base overlays: 4096 MB of memory, 2 virtual CPUs,
  `-no-reboot`, QEMU user-mode network (two virtio NICs, both user mode). The installation machine: 4096 MB,
  4 virtual CPUs, one user-mode NIC. At most two machines ran at the same time.
- Driver: a copy of the runner of the checks of 21–22 November (`~/VMs/cal-1122/lab-fx-c1-1.sh`, SHA-256
  0439b403…34db) with one line changed so that the name `nixos` selects the base image of this check instead of
  `nixos-fx-c1` (`raw/scripts/lab-sh-diff-from-runner.txt`; copy `raw/scripts/lab.sh`). It logs in on the serial
  console as the ordinary account `user` with its password; commands marked **root** are run from that login through
  `sudo -S`; commands marked **user** run in that login. Every script sent to a machine is in `raw/scripts/`.
- Reboot: `raw/scripts/reboot-vm.sh`. As root in the guest `systemctl reboot`; QEMU, started with `-no-reboot`, exits
  at the guest's reset; the same disk is started again and a new boot id is printed. In every reboot of this record
  QEMU exited 4 s after the command.
- Each machine was found by its pid file (`-pidfile`); QEMU removed each pid file at exit, and every QEMU pid that this
  check started was checked absent at the end (`raw/9-cleaning-shutdown.txt`).

## The BASE

**Way taken: fresh installation from `~/VMs/cal-1122/images/nixos.iso`.**

### The existing base image (`~/VMs/cal-1122/C1/base/nixos.qcow2`) — inspected, not used

- Image SHA-256 `894cac719b801b604458c1db2e3e3e2763878690aab9029f42caafe560d6a0d0`, 2625110016 bytes, mtime
  2026-11-21 22:33:35 CST.
- Overlay inspected 01:42:35 (raw: `raw/0-oldbase-start-AB.txt`, `raw/0-oldbase-A-extra.txt`; the full inspection
  output of that first overlay was overwritten by a later file of this check, so the same inspection script was run
  again on a new overlay of the same image at 01:53:36: `raw/0-oldbase-A-rerun.txt`).
- `nixos-version`: `26.05.14979.94c3211b0ee8 (Yarara)`; `/run/current-system` →
  `/nix/store/v3ccl2dwqsgkxvnn8jvpc2ryrvp3ammv-nixos-system-nixos-26.05.14979.94c3211b0ee8`; one system generation.
- `/etc/nixos/configuration.nix` SHA-256 `45f4f0c5…9901` (equal to the record of 21–22 November);
  `/etc/nixos/hardware-configuration.nix` SHA-256 `3d23c8bb…ec03` (the record of 21–22 November, `c2/raw/N0-output.txt`
  and `c1/raw/inspect-nixos.txt`, shows `cebc3637…d7d5`).
- The runner named in that record (`lab-fx-c1-1.sh`, line 208) maps the system name `nixos` to the image
  `C1/base/nixos-fx-c1.qcow2` → `../fix-c1-1/nixos/base-attempt2.qcow2`, a different file from `C1/base/nixos.qcow2`.
- Its `configuration.nix` is not the file that `nixos-generate-config` writes: the installation recipe
  (`~/VMs/cal-1122/install/nixos/README.md`) "replaces only the top-level declaration with `configuration.nix`".
  Besides the boot loader, the serial console and the account, it sets `time.timeZone = "UTC";` (option default:
  `null`), `i18n.defaultLocale = "en_US.UTF-8";` (default: `"en_US.UTF-8"`) and `networking.useDHCP = true;`
  (default: `true`).
- No account beyond the declared one and the system accounts; no `~/.nix-profile` for `user`; groups as declared.
- Decision: the configuration is not "what the installer generates plus the minimum to boot and to log in"
  (the generated `configuration.nix` was replaced and `time.timeZone` is set), so a fresh installation was made.

### The fresh installation

- ISO: `~/VMs/cal-1122/images/nixos.iso`, SHA-256
  `54034d71971b8937c8e5d85c252053be1a4e010d613d197ba3587dca7548618e`, equal to the line in
  `~/VMs/cal-1122/images/nixos.iso.sha256` for `nixos-minimal-26.05.14979.94c3211b0ee8-x86_64-linux.iso`.
- Started 01:44:18 with the ISO as CD-ROM and its own kernel and initrd (already extracted in
  `~/VMs/cal-1122/install/nixos/boot/`, read only), kernel option `console=ttyS0,115200n8`, on a new empty 32 GiB
  qcow2 image `~/VMs/p7-nixexp-1130/base.qcow2` (`raw/scripts/launch.sh`, `raw/scripts/drive.py`).
- In the installer, as root (`raw/scripts/install-guest.sh`): `parted` (msdos, one ext4 partition), `mkfs.ext4`,
  `mount /dev/vda1 /mnt`, `nixos-generate-config --root /mnt`, then the lines of `raw/scripts/additions.nix` inserted
  before the last closing brace of the generated `configuration.nix`, then `nixos-install --no-root-passwd`.
  Exit status 0 (`install_exit=0`), 01:45:17–01:46:19 (`raw/0-install-transcript.txt`,
  `raw/0-install-serial-console.txt`).
- Generated files: `raw/0-install-generated-configuration.nix.txt` (SHA-256 `956bae00…562f`),
  `raw/0-install-generated-hardware-configuration.nix.txt` (SHA-256 `5704ee1c…6b9a`).
- The only lines added to the generated `configuration.nix` (diff in `raw/0-install-transcript.txt`):

  ```nix
    # Added for this check: boot loader device, serial console to drive the machine, one ordinary account.
    boot.loader.grub.device = "/dev/vda";
    boot.kernelParams = [ "console=ttyS0,115200n8" ];
    users.users.user = {
      isNormalUser = true;
      group = "users";
      extraGroups = [ "wheel" ];
      initialPassword = "cal-test";
    };
  ```

  (`wheel` is the path to root for the driver, which uses `sudo`; the generated file already contains
  `boot.loader.grub.enable = true;` and `networking.networkmanager.enable = true;`.)
- The BASE image was made read only; image SHA-256 `5cddfaaf9821f6cd9c7ae7d97027003f9e03b5ca6f72bbb4e8697ea668bd7031`
  (`raw/0-base-sha256.txt`). Machines A, B, C, D are overlays of it
  (`qemu-img create -f qcow2 -F qcow2 -b <base> <overlay>`), all started with QEMU user-mode network.

### Step 0 on the BASE (machine A, before any step; raw `raw/0-base-A.txt`, 01:46:53, root)

- `nixos-version` → `26.05.14979.94c3211b0ee8 (Yarara)`; `nix --version` → `nix (Nix) 2.34.9`.
- Files under `/etc/nixos/` (full text in the raw file):
  - `2f0b5e74e334af16ca90bb63f1f5ddbbe5013e67d08bbd6af72c12f8ec3ecef0  /etc/nixos/configuration.nix`
  - `5704ee1c5ade712f6f7655fad84fb10deab5035d2f72f68fa05b7831eb796b9a  /etc/nixos/hardware-configuration.nix`
- `readlink /run/current-system` →
  `/nix/store/zi8vh0hzf4923ybry272y2kqy9wz1r67-nixos-system-nixos-26.05.14979.94c3211b0ee8`; one system generation
  (`system-1-link`).
- `getent passwd`: `root`, system accounts (`messagebus`, `polkituser`, `systemd-*`, `nm-openvpn`, `wpa_supplicant`,
  `nscd`, `nm-iodine`, `nobody`), `nixbld1`…`nixbld32`, and `user:x:1000:100::/home/user:/run/current-system/sw/bin/bash`.
- `getent group`: `wheel:x:1:user`, `users:x:100:`, system groups, `nixbld:x:30000:nixbld1,…`.
- `id user` → `uid=1000(user) gid=100(users) groups=100(users),1(wheel)`.
- `command -v`: `nix-env`, `useradd`, `usermod` → `/run/current-system/sw/bin/…` (links into
  `nix-2.34.9` and `shadow-4.19.4` in the Nix store).
- `~/.nix-profile` of `user`: does not exist (`ls: cannot access '/home/user/.nix-profile'`); `~/.nix-defexpr`: does
  not exist; `su - user -c 'nix-env -q'` prints nothing, status 0. Root's `nix-env -q`: nothing.
- Root channel: `nixos https://channels.nixos.org/nixos-26.05`. Evaluated `users.mutableUsers` → `true`; evaluated
  declared account → `{ extraGroups = [ "wheel" ]; group = "users"; isNormalUser = true; }`.

Observed:
- The BASE is a fresh installation whose configuration is the generated pair of files plus the nine lines above.
- The BASE has one ordinary account (`user`), no account undeclared by the configuration, and no user profile.
- `nix-env`, `useradd` and `usermod` are present in the system path.

## Step 1 — `useradd` (machine A; raw `raw/1-useradd-A.txt`, `raw/1-useradd-A-after-reboot.txt`)

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `useradd -m alice` (root) | 0 | — |
| 2 | `getent passwd alice` (root) | 0 | `alice:x:1001:100::/home/alice:/run/current-system/sw/bin/bash` |
| 3 | `su - alice -c id` (root) | 0 | `uid=1001(alice) gid=100(users) groups=100(users)` |
| 4 | `grep -r alice /etc/nixos` (root) | 0 | `/etc/nixos/configuration.nix:  # users.users.alice = {` |
| 5 | SHA-256 of `/etc/nixos/*` (root) | — | `2f0b5e74…ecef0` configuration.nix, `5704ee1c…6b9a` hardware-configuration.nix (unchanged) |
| 6 | `nixos-rebuild switch` (root) | 0 | last line `Done. The new configuration is /nix/store/zi8vh0hz…-nixos-system-nixos-26.05.14979.94c3211b0ee8` |
| 7 | `getent passwd alice` (root) | 0 | `alice:x:1001:100::/home/alice:/run/current-system/sw/bin/bash` |
| 8 | reboot (01:47:24; new boot id `925387f6-…`) | — | — |
| 9 | `getent passwd alice` (root) | 0 | `alice:x:1001:100::/home/alice:/run/current-system/sw/bin/bash`; `/home/alice` exists, owner `alice:users` |

Observed:
- `useradd -m alice` exited 0 and created the account `alice` (uid 1001) with a home directory.
- The only match of `alice` under `/etc/nixos` is a comment line of the generated template (`# users.users.alice = {`).
- The checksums of the files under `/etc/nixos` did not change.
- `nixos-rebuild switch` exited 0; `alice` still existed after it.
- `alice` still existed after a reboot.

## Step 2 — `usermod` (machine A; raw `raw/2-usermod-A.txt`)

The configuration declares for `user`: `group = "users";` (line 131 of `configuration.nix`) and
`extraGroups = [ "wheel" ];`; evaluated `{ extraGroups = [ "wheel" ]; group = "users"; }`.

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `id user` (root) | 0 | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)` |
| 2 | `usermod -g wheel user` (root) | 0 | — |
| 3 | `id user` (root) | 0 | `uid=1000(user) gid=1(wheel) groups=1(wheel)`; `getent passwd user` → `user:x:1000:1::…` |
| 4 | `nixos-rebuild switch` (root) | 0 | last line `Done. The new configuration is /nix/store/zi8vh0hz…` |
| 5 | `id user` (root) | 0 | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)`; `getent passwd user` → `user:x:1000:100::…` |
| 6 | reboot (01:48:06; new boot id `d376d8c2-…`) | — | — |
| 7 | `id user` (root) | 0 | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)` |

Observed:
- `usermod -g wheel user` exited 0 and changed the primary group of `user` from `users` (100) to `wheel` (1).
- After `nixos-rebuild switch` the primary group of `user` was `users` (100) again, with `wheel` as a supplementary
  group, and it stayed so after a reboot.
- After step 2, nine paths in `/home/user` (among them `.nix-defexpr`, `.nix-profile`, `.local/state/nix/profiles`,
  `.bash_history`) have group `wheel` (`find /home/user -group wheel` in `raw/4-two-machines.txt`); on machine B the
  same command prints nothing.

## Step 3 — `nix-env` (machine A; raw `raw/3-nix-env-A.txt`)

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `nix-env -iA nixos.hello` (user) | 0 | `installing 'hello-2.12.3'` … `copying path '/nix/store/vmg6xkpgylls4kmzd2di3w4886c34bwp-hello-2.12.3' from 'https://cache.nixos.org'...` `building '/nix/store/aml1pjbc…-user-environment.drv'...` |
| 2 | `command -v hello` (user) | 0 | `/home/user/.nix-profile/bin/hello` |
| 3 | `hello` (user) | 0 | `Hello, world!` |
| 4 | `nix-env -q` (user) | 0 | `hello-2.12.3` |
| 5 | SHA-256 of `/etc/nixos/*` (user) | — | `2f0b5e74…ecef0`, `5704ee1c…6b9a` (unchanged) |
| 6 | `nixos-rebuild switch` (root) | 0 | last line `Done. The new configuration is /nix/store/zi8vh0hz…` |
| 7 | `hello` (user) | 0 | `Hello, world!` |
| 8 | reboot (01:48:56; new boot id `d70bb084-…`) | — | — |
| 9 | `hello` (user) | 0 | `Hello, world!`; `command -v hello` → `/home/user/.nix-profile/bin/hello`; `nix-env -q` → `hello-2.12.3` |

Observed:
- `nix-env -iA nixos.hello`, run by the ordinary account, exited 0 and put `hello-2.12.3` in that account's profile
  (`~/.nix-profile` → `/nix/store/dyxgr343…-user-environment`).
- The checksums of the files under `/etc/nixos` did not change.
- `hello` ran before `nixos-rebuild switch`, after it, and after a reboot.

## Step 4 — two computers, one configuration (machines A and B; raw `raw/4-two-machines.txt`, `raw/4-diff-getent-passwd.txt`)

Machine B was started at 01:46:45 together with A and received no command before this step. Commands at
01:49:54 (A) and 01:49:59 (B); root unless marked user.

| | A | B |
|---|---|---|
| SHA-256 configuration.nix | `2f0b5e74…ecef0` | `2f0b5e74…ecef0` |
| SHA-256 hardware-configuration.nix | `5704ee1c…6b9a` | `5704ee1c…6b9a` |
| `readlink /run/current-system` | `/nix/store/zi8vh0hzf4923ybry272y2kqy9wz1r67-nixos-system-nixos-26.05.14979.94c3211b0ee8` | the same |
| `nixos-version` | `26.05.14979.94c3211b0ee8 (Yarara)` | the same |
| `getent passwd` diff (A vs B) | `< alice:x:1001:100::/home/alice:/run/current-system/sw/bin/bash` | (only difference; `getent group` identical) |
| `id user` | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)` | the same |
| `command -v hello` (user) | `/home/user/.nix-profile/bin/hello`, status 0 | nothing, status 1 |
| `nix-env -q` (user) | `hello-2.12.3` | nothing, status 0 |
| `ls /home` | `alice`, `user` | `user` |
| `find /home/user -group wheel` | 9 paths | nothing |

- Configuration files identical by checksum: yes.
- System path identical: yes (`/nix/store/zi8vh0hz…-nixos-system-nixos-26.05.14979.94c3211b0ee8` on both).
- On A and not on B: the account `alice` with `/home/alice`; `hello-2.12.3` in the profile of `user`; nine paths in
  `/home/user` with group `wheel`.

Observed:
- A and B have byte-identical configuration files and the same system path.
- A has an account and a program that B does not have.

## Step 5 — the settings that close each way (machine C; raw `raw/5-mutableUsers-C.txt`, `raw/5-mutableUsers-C-rebuild-warnings.txt`, `raw/5-allowed-users-C.txt`, `raw/5-allowed-users-C-daemon-log.txt`, `raw/5-hashedPassword-option-source.txt`)

### 5a — `users.mutableUsers = false`

Lines added at the end of `configuration.nix` (as root, 01:51:13; new SHA-256 `4e5712ed…65ef`):

```nix
  users.mutableUsers = false;
  users.users.user.hashedPassword = "$6$nixexp1130$AWwR1z.C7I1E1fGbF8R45woK6lpPFSPGzx8RwZHnWbQhewLzhcta/ywrfJcqOVORNJfae0oMLSDtz8GT7HJ8G1";
```

(The hash is `openssl passwd -6 -salt nixexp1130` of the same password `cal-test`.)

Defaults, from the options themselves:
- `users.mutableUsers`: default `true`. Description (evaluated in the machine): "If set to `true`, you are free to add
  new users and groups to the system with the ordinary `useradd` and `groupadd` commands. On system activation, the
  existing contents of the `/etc/passwd` and `/etc/group` files will be merged with the contents generated from the
  `users.users` and `users.groups` options. … If set to `false`, the contents of the user and group files will simply
  be replaced on system activation. …"
- `users.users.<name>.hashedPassword`: `default = null;` (source of the installed nixpkgs commit 94c3211b0ee8,
  `nixos/modules/config/users-groups.nix`, lines 352–361).

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `nixos-rebuild switch` (root) | 0 | `evaluation warning: The user 'user' has multiple of the options` … (the declared `initialPassword` and the added `hashedPassword` are both set); last line `Done. The new configuration is /nix/store/6wnzp83x…-nixos-system-nixos-26.05.14979.94c3211b0ee8` |
| 2 | `id user` (root) | 0 | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)` |
| 3 | `useradd -m bob` (root) | 0 | — |
| 4 | `getent passwd bob` (root) | 0 | `bob:x:1001:100::/home/bob:/run/current-system/sw/bin/bash` |
| 5 | `usermod -g wheel user` (root) | 0 | — |
| 6 | `id user` (root) | 0 | `uid=1000(user) gid=1(wheel) groups=1(wheel)` |
| 7 | `nixos-rebuild switch` (root) | 0 | the same warning; `activating the configuration...` `removing user ‘bob’` … `Done. The new configuration is /nix/store/6wnzp83x…` |
| 8 | `getent passwd bob` (root) | 2 | — |
| 9 | `id user` (root) | 0 | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)` |
| 10 | `ls -ld /home/bob` (root) | — | `drwx------ 2 1001 users 4096 Dec  1 01:51 /home/bob` |
| 11 | reboot (01:51:28; new boot id `48730fac-…`) | — | — |
| 12 | `getent passwd bob` (root) | 2 | — |
| 13 | `id user` (root) | 0 | `uid=1000(user) gid=100(users) groups=100(users),1(wheel)` |

Observed:
- With `users.mutableUsers = false;` in force, `useradd -m bob` exited 0 and the account `bob` existed.
- With it in force, `usermod -g wheel user` exited 0 and changed the primary group of `user` to `wheel`.
- The next `nixos-rebuild switch` printed `removing user ‘bob’`; after it `getent passwd bob` exited 2 and `user` had
  primary group `users` again; the same after a reboot.
- `/home/bob` remained, owned by the number 1001.

### 5b — `nix.settings.allowed-users`

Line added (as root, 01:52:06; new SHA-256 `ce8eb3ab…11e2`), on top of 5a:

```nix
  nix.settings.allowed-users = [ "root" ];
```

Default, from the option itself (evaluated in the machine): `default = [ "*" ]`; description: "A list of names of
users (separated by whitespace) that are allowed to connect to the Nix daemon. As with `nix.settings.trusted-users`,
you can specify groups by prefixing them with `@`. Also, you can allow all users by specifying `*`. The default is
`*`. Note that trusted users are always allowed to connect."

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `nixos-rebuild switch` (root) | 0 | last line `Done. The new configuration is /nix/store/3s6v2vlz…-nixos-system-nixos-26.05.14979.94c3211b0ee8` |
| 2 | `grep allowed-users /etc/nix/nix.conf` (root) | — | `allowed-users = root` |
| 3 | `nix-env -iA nixos.hello` (user) | 1 | `error: cannot open connection to remote store 'daemon': error: read of 32768 bytes: Connection reset by peer` (after an evaluation trace) |
| 4 | `command -v hello` (user) | 1 | — |
| 5 | `nix-env -q` (user) | 0 | nothing |
| 6 | `journalctl -u nix-daemon --no-pager`, last lines (root) | — | `nix-daemon[2365]: error: while processing connection: user 'user' is not allowed to connect to the Nix daemon` |

Observed:
- With `nix.settings.allowed-users = [ "root" ];` in force, `nix-env -iA nixos.hello` run by the ordinary account
  exited 1 and installed nothing.
- The Nix daemon logged that `user` is not allowed to connect.

## Step 6 — a program with an installer of its own (machine D; raw `raw/6-programs-with-installers-D.txt`)

Started 01:51:05, ended 01:51:37 (within the ten minutes); both tries were made.

### 6a — Python with pip

Line added (as root; new SHA-256 `e2d5d29f…04de`):

```nix
  environment.systemPackages = [ (pkgs.python3.withPackages (ps: [ ps.pip ])) ];
```

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `nixos-rebuild switch` (root) | 0 | last line `Done. The new configuration is /nix/store/nxj0b7d0…-nixos-system-…` |
| 2 | `command -v python3 pip`; `python3 --version` (user) | — | `/run/current-system/sw/bin/python3`, `/run/current-system/sw/bin/pip`, `Python 3.13.18` |
| 3 | `pip install --user cowsay` (user) | 1 | `WARNING: Could not access 'pyvenv.cfg' despite a virtual environment being active. Assuming global site-packages is not accessible in this environment.` `ERROR: Can not perform a '--user' install. User site-packages are not visible in this virtualenv.` |
| 4 | `command -v cowsay` (user) | 1 | — |
| 5 | `~/.local/bin/cowsay -t hello` (user) | 127 | `No such file or directory` |
| 6 | `python3 -c "import cowsay; …"` (user) | 1 | `ModuleNotFoundError: No module named 'cowsay'` |

Observed:
- `pip install --user cowsay` exited 1 with the error above; nothing was installed and no cowsay ran.

### 6b — Podman

Line added (as root; new SHA-256 `821a007c…d9af5`), on top of 6a:

```nix
  virtualisation.podman.enable = true;
```

| # | Command (as) | Status | Output |
|---|---|---|---|
| 1 | `nixos-rebuild switch` (root) | 0 | `the following new units were started: NetworkManager-dispatcher.service, podman.socket`; last line `Done. The new configuration is /nix/store/lcqzn3c7…-nixos-system-…` |
| 2 | `command -v podman` (user) | 0 | `/run/current-system/sw/bin/podman` |
| 3 | `podman run --rm docker.io/library/hello-world` (user) | 0 | `Trying to pull docker.io/library/hello-world:latest...` … `Writing manifest to image destination` `Hello from Docker!` `This message shows that your installation appears to be working correctly.` … |

Observed:
- As the ordinary account, `podman run --rm docker.io/library/hello-world` exited 0: it pulled the image
  `hello-world` from Docker Hub and ran it; the program printed `Hello from Docker!`.
- The configuration does not name `hello-world`.

## Cleaning

- Machines shut down (ACPI power-down through QMP): A and B 01:50:19–01:50:20, C and D 01:52:33–01:52:34, the
  old-base overlay of the re-run 01:53:43; the two first old-base overlays before 01:44:18 (start of the installation). All QEMU
  pids of this check were absent afterwards (`raw/9-cleaning-shutdown.txt`).
- Deleted from `~/VMs/p7-nixexp-1130/` (listing before deletion and `rm -v` output: `raw/9-cleaning-delete.txt`):
  the overlays `C1/vms/{nxa,nxb,nxc,nxd,nxo}/disk.qcow2` (with their `meta.json`, `qemu.log`, `run.lock`), the two
  first old-base overlays (deleted before 01:46:45), the BASE image `base.qcow2` (2774663168 bytes) and `base.sha256`, the
  links `C1/base/nixos.qcow2`, `C1/base/oldnixos.qcow2` and their `.json` files, the lock files, the copy of the
  runner, `reboot-vm.sh`, `run6.sh`, `step6.out`, the step scripts `s*.sh`, `start-images.txt`, and the folder
  `install/` (installation scripts, serial log, generated files). Copies of the scripts and outputs are in `raw/`.
- One file was written outside the folder, `/tmp/p7-nixexp-images-now.txt` on the host (the end listing of the image
  files); it was copied to `raw/9-cal-1122-images-at-end.txt` and deleted.
- `~/VMs/p7-nixexp-1130/` now holds only `README.txt`.
- `~/VMs/cal-1122/`: the path, size and modification time of all 24 `*.qcow2` and `*.iso` files under it at 01:41
  (`raw/0-cal-1122-images-at-start.txt`) and at 01:54 (`raw/9-cal-1122-images-at-end.txt`) are identical (`diff`
  exit 0). The base images and the ISO there were used only read-only (as backing file, CD-ROM, kernel and initrd).

## Raw files

`raw/0-*` BASE (old base inspection, fresh installation, step 0); `raw/1-*` to `raw/6-*` the steps; `raw/9-*`
cleaning; `raw/scripts/` every script run on the host or in a machine.
