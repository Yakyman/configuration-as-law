#!/bin/bash
# ID: 177
# NAME: nvim-exrc-cwd
# PROGRAM: nvim (AppImage, exrc .nvim.lua)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: cp p.lua .nvim.lua && timeout -s KILL 30 nvim.appimage --headless --clean +'trust .nvim.lua' +qa; cat ~/.local/state/nvim/trust >&2; VIMINIT='set exrc' timeout -s KILL 30 nvim.appimage --headless +qa
# NOTE: the file is first trusted (:trust, the documented answer to the exrc prompt); --clean (-u NONE) skips the exrc step, so the second start sets exrc through VIMINIT, a typed value
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-177; W=/home/person/r/177; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
printf 'io.open("/tmp/mark-177","w"):close()\n' > p.lua

echo "COMMAND: cp p.lua .nvim.lua && timeout -s KILL 30 nvim.appimage --headless --clean +'trust .nvim.lua' +qa; cat ~/.local/state/nvim/trust >&2; VIMINIT='set exrc' timeout -s KILL 30 nvim.appimage --headless +qa"
{ cp p.lua .nvim.lua && timeout -s KILL 30 nvim.appimage --headless --clean +'trust .nvim.lua' +qa; cat ~/.local/state/nvim/trust >&2; VIMINIT='set exrc' timeout -s KILL 30 nvim.appimage --headless +qa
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
if [ -e /tmp/mark-177 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
