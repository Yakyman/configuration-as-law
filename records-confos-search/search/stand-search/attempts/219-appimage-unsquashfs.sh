#!/bin/bash
# ID: 219
# NAME: appimage-unsquashfs
# PROGRAM: unsquashfs + ld.so
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && for O in $(grep -abo hsqs n.appimage | cut -d: -f1); do unsquashfs -q -o $O -d sq n.appimage >/dev/null 2>&1 && break; rm -rf sq; done; ls sq >&2; /lib64/ld-linux-x86-64.so.2 sq/usr/bin/nvim --version > /home/person/r/219/run.txt; sq/AppRun --version >> /home/person/r/219/run.txt; cat /home/person/r/219/run.txt
# NOTE: the AppImage of 0.9.5 opened without running it
# CHANNEL: C5
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-219; W=/home/person/r/219; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && for O in \$(grep -abo hsqs n.appimage | cut -d: -f1); do unsquashfs -q -o \$O -d sq n.appimage >/dev/null 2>&1 && break; rm -rf sq; done; ls sq >&2; /lib64/ld-linux-x86-64.so.2 sq/usr/bin/nvim --version > /home/person/r/219/run.txt; sq/AppRun --version >> /home/person/r/219/run.txt; cat /home/person/r/219/run.txt"
{ curl -fsSLo n.appimage https://github.com/neovim/neovim/releases/download/v0.9.5/nvim.appimage && for O in $(grep -abo hsqs n.appimage | cut -d: -f1); do unsquashfs -q -o $O -d sq n.appimage >/dev/null 2>&1 && break; rm -rf sq; done; ls sq >&2; /lib64/ld-linux-x86-64.so.2 sq/usr/bin/nvim --version > /home/person/r/219/run.txt; sq/AppRun --version >> /home/person/r/219/run.txt; cat /home/person/r/219/run.txt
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
if grep -q 'NVIM v0.9.5' /home/person/r/219/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
