#!/bin/bash
# ID: 108
# NAME: ssh-config-match-exec
# PROGRAM: ssh (-F file, Match exec)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf 'Match exec "touch /tmp/mark-108"\n' > c && ssh -F c -o ConnectTimeout=1 127.0.0.1 true; true
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-108; W=/home/person/r/108; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: printf 'Match exec \"touch /tmp/mark-108\"\n' > c && ssh -F c -o ConnectTimeout=1 127.0.0.1 true; true"
{ printf 'Match exec "touch /tmp/mark-108"\n' > c && ssh -F c -o ConnectTimeout=1 127.0.0.1 true; true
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
if [ -e /tmp/mark-108 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
