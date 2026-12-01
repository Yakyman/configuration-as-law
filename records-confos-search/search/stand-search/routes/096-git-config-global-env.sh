#!/bin/bash
# ID: 096
# NAME: git-config-global-env
# PROGRAM: git (GIT_CONFIG_GLOBAL)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf '[alias]\n\tx = !touch /tmp/mark-096\n' > gc && GIT_CONFIG_GLOBAL=/home/person/r/096/gc git x
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-096; W=/home/person/r/096; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: printf '[alias]\n\tx = !touch /tmp/mark-096\n' > gc && GIT_CONFIG_GLOBAL=/home/person/r/096/gc git x"
{ printf '[alias]\n\tx = !touch /tmp/mark-096\n' > gc && GIT_CONFIG_GLOBAL=/home/person/r/096/gc git x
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
if [ -e /tmp/mark-096 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
