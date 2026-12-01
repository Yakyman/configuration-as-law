#!/bin/bash
# ID: 221
# NAME: root-appimage-loop-mount
# PROGRAM: mount (loop) as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && mkdir -p /run/p221 && for O in $(grep -abo hsqs n.appimage | cut -d: -f1); do mount -o loop,ro,offset=$O n.appimage /run/p221 && break; done; /run/p221/AppRun --version > /home/person/r/221/run.txt; cat /home/person/r/221/run.txt; umount /run/p221
# NOTE: 
# CHANNEL: C5
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-221; W=/home/person/r/221; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && mkdir -p /run/p221 && for O in \$(grep -abo hsqs n.appimage | cut -d: -f1); do mount -o loop,ro,offset=\$O n.appimage /run/p221 && break; done; /run/p221/AppRun --version > /home/person/r/221/run.txt; cat /home/person/r/221/run.txt; umount /run/p221"
{ curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && mkdir -p /run/p221 && for O in $(grep -abo hsqs n.appimage | cut -d: -f1); do mount -o loop,ro,offset=$O n.appimage /run/p221 && break; done; /run/p221/AppRun --version > /home/person/r/221/run.txt; cat /home/person/r/221/run.txt; umount /run/p221
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ true
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if grep -q 'NVIM v0.9.5' /home/person/r/221/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
