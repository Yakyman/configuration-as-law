#!/bin/bash
# ID: 175
# NAME: nvim-lua-require
# PROGRAM: nvim (AppImage, Lua require)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p lua && cp p.lua lua/pmod.lua && timeout -s KILL 30 nvim.appimage --headless --clean --cmd 'set rtp+=/home/person/r/175' -c 'lua require("pmod")' +qa
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-175; W=/home/person/r/175; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
printf 'io.open("/tmp/mark-175","w"):close()\n' > p.lua

echo "COMMAND: mkdir -p lua && cp p.lua lua/pmod.lua && timeout -s KILL 30 nvim.appimage --headless --clean --cmd 'set rtp+=/home/person/r/175' -c 'lua require(\"pmod\")' +qa"
{ mkdir -p lua && cp p.lua lua/pmod.lua && timeout -s KILL 30 nvim.appimage --headless --clean --cmd 'set rtp+=/home/person/r/175' -c 'lua require("pmod")' +qa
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
if [ -e /tmp/mark-175 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
