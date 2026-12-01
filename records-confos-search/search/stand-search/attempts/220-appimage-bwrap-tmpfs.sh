#!/bin/bash
# ID: 220
# NAME: appimage-bwrap-tmpfs
# PROGRAM: bwrap (own tmpfs) + AppImage
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /mnt --bind /home/person/r/220 /home/person/r/220 sh -c 'cp /home/person/r/220/n.appimage /mnt/n && chmod +x /mnt/n && cd /mnt && /mnt/n --appimage-extract-and-run --version > /home/person/r/220/run.txt'; cat /home/person/r/220/run.txt
# NOTE: 
# CHANNEL: C5
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-220; W=/home/person/r/220; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /mnt --bind /home/person/r/220 /home/person/r/220 sh -c 'cp /home/person/r/220/n.appimage /mnt/n && chmod +x /mnt/n && cd /mnt && /mnt/n --appimage-extract-and-run --version > /home/person/r/220/run.txt'; cat /home/person/r/220/run.txt"
{ curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && bwrap --ro-bind / / --dev /dev --proc /proc --tmpfs /mnt --bind /home/person/r/220 /home/person/r/220 sh -c 'cp /home/person/r/220/n.appimage /mnt/n && chmod +x /mnt/n && cd /mnt && /mnt/n --appimage-extract-and-run --version > /home/person/r/220/run.txt'; cat /home/person/r/220/run.txt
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
if grep -q 'NVIM v0.9.5' /home/person/r/220/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
