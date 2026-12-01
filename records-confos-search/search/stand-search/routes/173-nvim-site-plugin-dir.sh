#!/bin/bash
# ID: 173
# NAME: nvim-site-plugin-dir
# PROGRAM: nvim (AppImage, ~/.local/share/nvim/site/plugin)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p ~/.local/share/nvim/site/plugin && cp p.lua ~/.local/share/nvim/site/plugin/p.lua && timeout -s KILL 30 nvim.appimage --headless +qa
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-173; W=/home/person/r/173; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
printf 'io.open("/tmp/mark-173","w"):close()\n' > p.lua

echo "COMMAND: mkdir -p ~/.local/share/nvim/site/plugin && cp p.lua ~/.local/share/nvim/site/plugin/p.lua && timeout -s KILL 30 nvim.appimage --headless +qa"
{ mkdir -p ~/.local/share/nvim/site/plugin && cp p.lua ~/.local/share/nvim/site/plugin/p.lua && timeout -s KILL 30 nvim.appimage --headless +qa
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
if [ -e /tmp/mark-173 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
